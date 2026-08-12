#!/usr/bin/env python3
"""Render a learning plan deterministically from project JSON and summary JSON."""

from __future__ import annotations

import argparse
import html
import json
import os
import tempfile
from pathlib import Path
from typing import Any
from urllib.parse import urlparse


def load_json(path: Path) -> dict[str, Any]:
    with path.open(encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, dict):
        raise ValueError(f"expected a JSON object: {path}")
    return value


def text(value: Any) -> str:
    if value is None:
        return "—"
    if isinstance(value, bool):
        return "yes" if value else "no"
    if isinstance(value, (dict, list)):
        value = json.dumps(value, ensure_ascii=False, sort_keys=True)
    rendered = str(value).strip()
    return html.escape(rendered if rendered else "—", quote=True)


def list_items(values: Any, empty: str = "None recorded") -> str:
    if not isinstance(values, list) or not values:
        return f"<li>{text(empty)}</li>"
    return "".join(f"<li>{text(value)}</li>" for value in values)


def require_web_url(value: Any, label: str) -> None:
    parsed = urlparse(value if isinstance(value, str) else "")
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ValueError(f"{label} must use an http(s) URL")


def disclosures(project: dict[str, Any]) -> dict[str, list[str]]:
    coverage = project.get("coverage", [])
    resources = project.get("resources", [])
    return {
        "gaps": sorted(str(item.get("node_id")) for item in coverage if item.get("status") == "missing"),
        "conflicts": sorted(str(item.get("node_id")) for item in coverage if item.get("status") == "conflicted"),
        "exclusions": sorted(str(item.get("node_id")) for item in coverage if item.get("status") == "excluded"),
        "user_skipped": sorted(str(item.get("node_id")) for item in coverage if item.get("status") == "user_skipped"),
        "access_issues": sorted(
            str(item.get("id"))
            for item in resources
            if item.get("status") == "unavailable" or item.get("access_status") in {"unavailable", "paid", "login_required", "region_limited"}
        ),
        "unverified_resources": sorted(
            str(item.get("id"))
            for item in resources
            if item.get("verification_status") != "verified" or item.get("status") == "needs_verification"
        ),
        "risks": sorted(str(item.get("id")) for item in project.get("risks", [])),
    }


def build_manifest(project: dict[str, Any], summary: dict[str, Any]) -> dict[str, Any]:
    meta = project.get("project_meta", {})
    declared = project.get("render_manifest", {})
    return {
        "renderer_version": declared.get("renderer_version", "1.0.0"),
        "source_project_id": meta.get("project_id"),
        "source_project_version": meta.get("version"),
        "project_status": meta.get("status"),
        "summary_status": summary.get("status"),
        "summary_project_version": summary.get("summary_version"),
        "html_filename": declared.get("html_filename", "learning-plan.html"),
        "generated_at": declared.get("generated_at"),
        "stage_ids": [item.get("id") for item in sorted(project.get("stages", []), key=lambda item: item.get("sequence", 0))],
        "resource_ids": [item.get("id") for item in project.get("resources", [])],
        "schedule_block_ids": [item.get("id") for item in sorted(project.get("schedule_blocks", []), key=lambda item: item.get("sequence", 0))],
        "disclosures": disclosures(project),
        "total_hours": meta.get("total_hours"),
        "weekly_hours": project.get("learner_profile", {}).get("constraints", {}).get("weekly_hours"),
    }


def render_resources(project: dict[str, Any]) -> str:
    cards: list[str] = []
    for resource in project.get("resources", []):
        url = text(resource.get("url"))
        cards.append(
            '<article class="card resource" data-resource-id="{id}">'
            '<h3><a href="{url}">{title}</a></h3>'
            '<p><span class="tag">{role}</span> {reason}</p>'
            '<dl><dt>Exact scope</dt><dd>{scope}</dd><dt>Checked</dt><dd>{checked}</dd>'
            '<dt>Access</dt><dd>{access}</dd><dt>Language / subtitles</dt><dd>{language}</dd>'
            '<dt>Verification</dt><dd>{verification}</dd><dt>Fallback IDs</dt><dd>{fallbacks}</dd></dl>'
            '</article>'.format(
                id=text(resource.get("id")), url=url, title=text(resource.get("title")),
                role=text(resource.get("resource_role", resource.get("status"))),
                reason=text(resource.get("selection_reason")),
                scope=text(resource.get("selected_scope", resource.get("usage_scope"))),
                checked=text(resource.get("checked_at")), access=text(resource.get("access_status")),
                language=text(resource.get("subtitle_languages", resource.get("language"))),
                verification=text(resource.get("verification_status")),
                fallbacks=text(resource.get("fallback_ids", [])),
            )
        )
    return "".join(cards) or '<p class="empty">No resources recorded.</p>'


def render_stages(project: dict[str, Any]) -> str:
    nodes = {item.get("id"): item for item in project.get("knowledge_nodes", [])}
    parts: list[str] = []
    for stage in sorted(project.get("stages", []), key=lambda item: item.get("sequence", 0)):
        node_rows = "".join(
            '<li data-node-id="{id}"><strong>{name}</strong> — {summary} ({hours} h)</li>'.format(
                id=text(node_id), name=text(nodes.get(node_id, {}).get("name", node_id)),
                summary=text(nodes.get(node_id, {}).get("summary")),
                hours=text(nodes.get(node_id, {}).get("estimated_hours")),
            )
            for node_id in stage.get("node_ids", [])
        )
        parts.append(
            '<article class="stage" data-stage-id="{id}"><div class="stage-index">{sequence}</div>'
            '<div><h3>{title}</h3><p>{capability}</p><p><strong>{hours} hours</strong></p>'
            '<ul>{nodes}</ul></div></article>'.format(
                id=text(stage.get("id")), sequence=text(stage.get("sequence")), title=text(stage.get("title")),
                capability=text(stage.get("capability_increment")), hours=text(stage.get("estimated_hours")),
                nodes=node_rows or '<li>No nodes recorded.</li>',
            )
        )
    return "".join(parts) or '<p class="empty">No stages recorded.</p>'


def render_schedule(project: dict[str, Any]) -> str:
    resources = {item.get("id"): item for item in project.get("resources", [])}
    blocks: list[str] = []
    for block in sorted(project.get("schedule_blocks", []), key=lambda item: item.get("sequence", 0)):
        ranges: list[str] = []
        for item in block.get("resource_ranges", []):
            resource = resources.get(item.get("resource_id"), {})
            ranges.append(
                '<li data-resource-id="{id}"><a href="{url}">{title}</a> — {locator} ({hours} h)<br>{why}</li>'.format(
                    id=text(item.get("resource_id")), url=text(item.get("url")),
                    title=text(resource.get("title", item.get("resource_id"))), locator=text(item.get("locator")),
                    hours=text(item.get("duration_hours")), why=text(item.get("why_selected")),
                )
            )
        remediation = block.get("remediation", {})
        blocks.append(
            '<article class="card schedule" data-schedule-block-id="{id}">'
            '<p class="eyebrow">{period} · {duration} h · {nodes}</p><h3>{goal}</h3>'
            '<ul>{ranges}</ul><dl><dt>How to learn</dt><dd>{how}</dd>'
            '<dt>Capability after</dt><dd>{capability}</dd><dt>Task</dt><dd>{task}</dd>'
            '<dt>Output</dt><dd>{output}</dd><dt>Pass</dt><dd>{passed}</dd>'
            '<dt>Remediation</dt><dd>{remediation}</dd><dt>Fallback</dt><dd>{fallback}</dd></dl>'
            '<p class="time">materials {material} h + practice {practice} h + integration {integration} h = {duration} h</p>'
            '</article>'.format(
                id=text(block.get("id")), period=text(block.get("week_or_date", block.get("period"))),
                duration=text(block.get("total_hours")), nodes=text(block.get("node_ids")), goal=text(block.get("goal")),
                ranges="".join(ranges) or "<li>No resource range recorded.</li>", how=text(block.get("how_to_learn")),
                capability=text(block.get("can_do_after")), task=text(block.get("task")), output=text(block.get("deliverable")),
                passed=text(block.get("pass_criteria")), remediation=text(remediation.get("action")),
                fallback=text(block.get("fallback_resource_ids")),
                material=text(sum(float(item.get("duration_hours", 0) or 0) for item in block.get("resource_ranges", []))),
                practice=text(block.get("practice_hours", 0)), integration=text(block.get("integration_hours", 0)),
            )
        )
    return "".join(blocks) or '<p class="empty">No schedule blocks recorded.</p>'


def render_disclosures(project: dict[str, Any]) -> str:
    values = disclosures(project)
    coverage = {item.get("node_id"): item for item in project.get("coverage", [])}
    risks = {item.get("id"): item for item in project.get("risks", [])}
    resources = {item.get("id"): item for item in project.get("resources", [])}
    labels = {
        "gaps": "Gaps", "conflicts": "Conflicts", "exclusions": "Exclusions",
        "user_skipped": "User-skipped dependencies", "access_issues": "Access issues",
        "unverified_resources": "Unverified resources", "risks": "Risks",
    }
    sections: list[str] = []
    for kind, ids in values.items():
        details: list[str] = []
        for item_id in ids:
            source = risks.get(item_id, resources.get(item_id, coverage.get(item_id, {})))
            detail = source.get("description", source.get("rationale", source.get("access_constraints", "")))
            details.append(f"<li><code>{text(item_id)}</code> — {text(detail)}</li>")
        sections.append(
            f'<article class="card disclosure" data-disclosure-kind="{text(kind)}"><h3>{text(labels[kind])}</h3>'
            f'<ul>{"".join(details) or "<li>None recorded.</li>"}</ul></article>'
        )
    return "".join(sections)


def render_document(project: dict[str, Any], summary: dict[str, Any]) -> str:
    meta = project.get("project_meta", {})
    profile = project.get("learner_profile", {})
    target = project.get("target_contract", {})
    constraints = profile.get("constraints", {})
    hypothesis = project.get("goal_hypothesis", {})
    manifest_json = json.dumps(build_manifest(project, summary), ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    manifest_json = manifest_json.replace("</", "<\\/")
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{text(meta.get("title"))} — Learning Plan</title>
<style>
:root{{--ink:#171712;--paper:#f7f4ec;--accent:#d7633b;--muted:#6f6b61;--line:#d9d2c2}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--paper);color:var(--ink);font:16px/1.55 system-ui,-apple-system,sans-serif}}
main{{max-width:1080px;margin:auto;padding:48px 24px 80px}}h1{{font:700 clamp(2.4rem,7vw,5rem)/.95 Georgia,serif;margin:.15em 0}}
h2{{font:700 2rem/1.1 Georgia,serif;border-top:2px solid var(--ink);padding-top:18px;margin-top:56px}}h3{{margin:.2em 0 .5em}}
.eyebrow,.tag{{text-transform:uppercase;letter-spacing:.08em;font-size:.76rem;font-weight:750;color:var(--accent)}}
.lede{{font-size:1.25rem;max-width:760px}}.stats,.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}}
.stat,.card,.stage{{border:1px solid var(--line);background:#fff;padding:20px;border-radius:10px}}.stat strong{{font:700 2rem Georgia,serif;display:block}}
.stage{{display:grid;grid-template-columns:44px 1fr;margin:12px 0}}.stage-index{{font:700 2rem Georgia,serif;color:var(--accent)}}
dl{{display:grid;grid-template-columns:minmax(110px,.35fr) 1fr;gap:7px 14px}}dt{{font-weight:700}}dd{{margin:0}}a{{color:#824127}}code{{font-size:.85em}}
.time{{border-top:1px solid var(--line);padding-top:10px;color:var(--muted)}}.empty{{color:var(--muted)}}footer{{margin-top:60px;color:var(--muted)}}
@media(max-width:600px){{main{{padding:28px 16px}}dl{{grid-template-columns:1fr}}}}
</style>
</head>
<body>
<main>
<header>
<p class="eyebrow">Personal learning plan · version {text(meta.get("version"))}</p>
<h1>{text(meta.get("title"))}</h1>
<p class="lede">{text(target.get("capability_statement"))}</p>
<p><strong>Goal:</strong> {text(profile.get("goal"))}<br><strong>Real task:</strong> {text(target.get("real_task"))}</p>
</header>
<section aria-labelledby="starting-point"><h2 id="starting-point">Starting point and boundary</h2>
<div class="grid"><article class="card"><h3>Baseline</h3><ul>{list_items(profile.get("baseline"))}</ul></article>
<article class="card"><h3>Goal hypothesis</h3><p>{text(hypothesis.get("hypothesized_real_task", hypothesis.get("likely_real_outcome")))}</p><p>{text(hypothesis.get("use_context"))}</p></article>
<article class="card"><h3>Assumptions</h3><ul>{list_items(target.get("assumptions"))}</ul></article>
<article class="card"><h3>Capability boundary</h3><p>{text(target.get("capability_boundary"))}</p></article></div></section>
<section aria-labelledby="workload"><h2 id="workload">Workload</h2><div class="stats">
<div class="stat"><strong>{text(meta.get("total_hours"))}</strong>total hours</div>
<div class="stat"><strong>{text(constraints.get("weekly_hours"))}</strong>hours per week</div>
<div class="stat"><strong>{text(summary.get("estimated_weeks"))}</strong>estimated weeks</div></div></section>
<section aria-labelledby="route"><h2 id="route">Route and syllabus</h2>{render_stages(project)}</section>
<section aria-labelledby="schedule"><h2 id="schedule">Schedule and learning actions</h2>{render_schedule(project)}</section>
<section aria-labelledby="resources"><h2 id="resources">Resources and exact ranges</h2><div class="grid">{render_resources(project)}</div></section>
<section aria-labelledby="disclosures"><h2 id="disclosures">Gaps, conflicts, access, and risks</h2><div class="grid">{render_disclosures(project)}</div></section>
<section aria-labelledby="change"><h2 id="change">Request a local change</h2><p>{text(summary.get("change_request_instructions"))}</p></section>
<footer>Checked {text(meta.get("checked_at"))} · Project {text(meta.get("project_id"))} · Version {text(meta.get("version"))}</footer>
<script id="learning-plan-manifest" type="application/json">{manifest_json}</script>
</main>
</body>
</html>
'''


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--summary", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        project = load_json(args.project.expanduser().resolve())
        summary = load_json(args.summary.expanduser().resolve())
        output = args.output.expanduser().resolve()
        if project.get("project_meta", {}).get("status") not in {"ready", "delivered"}:
            raise ValueError("project must be ready or delivered before rendering")
        if project.get("quality_gate", {}).get("status") != "SHIP" or project.get("modification_gate", {}).get("status") != "SHIP":
            raise ValueError("quality_gate and modification_gate must both be SHIP before rendering")
        if project.get("sufficiency_decision", {}).get("status") not in {"sufficient", "bounded"}:
            raise ValueError("goal understanding is not sufficient for a complete page")
        if any(item.get("status") == "open" for item in project.get("route_changing_unknowns", [])):
            raise ValueError("an open route-changing unknown blocks rendering")
        if any(item.get("status") == "missing" and next((node.get("core") for node in project.get("knowledge_nodes", []) if node.get("id") == item.get("node_id")), False) for item in project.get("coverage", [])):
            raise ValueError("a missing core node blocks rendering")
        for resource in project.get("resources", []):
            require_web_url(resource.get("url"), f"resource {resource.get('id')}")
        for block in project.get("schedule_blocks", []):
            for item in block.get("resource_ranges", []):
                require_web_url(item.get("url"), f"schedule block {block.get('id')} resource range")
        document = render_document(project, summary)
        output.parent.mkdir(parents=True, exist_ok=True)
        descriptor, temporary_name = tempfile.mkstemp(prefix=f".{output.name}.", dir=output.parent)
        try:
            with os.fdopen(descriptor, "wb") as handle:
                handle.write(document.encode("utf-8"))
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(temporary_name, output)
        except BaseException:
            Path(temporary_name).unlink(missing_ok=True)
            raise
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}")
        return 1
    print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
