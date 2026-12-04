"""Command-line entry point.

Commands that are not built yet say so and exit with code 2, so nothing
fails silently (principle 3).
"""

from __future__ import annotations

import subprocess
from enum import StrEnum
from pathlib import Path
from typing import Annotated, NoReturn

import typer
from rich.console import Console
from rich.table import Table

from stagorix import __version__
from stagorix.doctor import Status, run_checks, system_summary

app = typer.Typer(
    help="Turn news and your own videos into branded vertical videos.",
    no_args_is_help=True,
    add_completion=False,
)
brand_app = typer.Typer(help="Manage brand profiles.", no_args_is_help=True)
app.add_typer(brand_app, name="brand")
models_app = typer.Typer(help="List and download ML models.", no_args_is_help=True)
app.add_typer(models_app, name="models")
sounds_app = typer.Typer(help="The sound effect library: list, build, listen.", no_args_is_help=True)
app.add_typer(sounds_app, name="sounds")

console = Console()

NOT_IMPLEMENTED_EXIT = 2


class Mode(StrEnum):
    NEWS = "news"
    EDIT = "edit"
    POLISH = "polish"
    CLIP = "clip"


def _planned(feature: str, phase: str) -> NoReturn:
    console.print(f"[yellow]{feature} is not implemented yet[/yellow] (roadmap phase {phase}).")
    raise typer.Exit(code=NOT_IMPLEMENTED_EXIT)


def _version_callback(value: bool) -> None:
    if value:
        console.print(f"stagorix {__version__}")
        raise typer.Exit()


@app.callback()
def main(
    version: Annotated[
        bool,
        typer.Option("--version", callback=_version_callback, is_eager=True, help="Show version and exit."),
    ] = False,
) -> None:
    """Stagorix command-line interface."""


@app.command()
def doctor() -> None:
    """Check that the tools Stagorix needs are installed."""
    checks = run_checks()
    table = Table(title=f"Stagorix {__version__} · {system_summary()}")
    table.add_column("Check")
    table.add_column("Status")
    table.add_column("Detail")
    table.add_column("Hint")
    style = {Status.OK: "green", Status.WARN: "yellow", Status.FAIL: "red"}
    for c in checks:
        table.add_row(c.name, f"[{style[c.status]}]{c.status}[/]", c.detail, c.hint)
    console.print(table)
    if any(c.status is Status.FAIL for c in checks):
        raise typer.Exit(code=1)


@app.command()
def verify(
    update: Annotated[
        bool, typer.Option("--update", help="Rewrite the golden references (run inside Docker).")
    ] = False,
    browser: Annotated[
        str | None,
        typer.Option("--browser-executable", help="Use this Chrome/Chromium instead of Remotion's."),
    ] = None,
) -> None:
    """Golden test: render a fixed video and compare it with the references."""
    from stagorix.verify import OUT_DIR, run_verify

    steps = run_verify(update=update, browser=browser)
    table = Table(title=f"Stagorix verify · {system_summary()}")
    table.add_column("Step")
    table.add_column("Result")
    table.add_column("Time")
    table.add_column("Detail")
    for s in steps:
        table.add_row(s.name, "[green]ok[/]" if s.ok else "[red]fail[/]", f"{s.seconds:.1f}s", s.detail)
    console.print(table)
    console.print(f"Output: {OUT_DIR}")
    if not all(s.ok for s in steps):
        raise typer.Exit(code=1)


@app.command()
def showcase(
    out: Annotated[Path, typer.Option("--out", help="Output video.")] = Path("workspace/showcase.mp4"),
    theme: Annotated[
        Path | None,
        typer.Option("--theme", help='JSON file like {"theme": {...}}; default is the neutral theme.'),
    ] = None,
    footage: Annotated[
        Path | None,
        typer.Option(
            "--footage",
            help="Analysis folder (e.g. workspace/analysis/raw2) to play the effects over your video.",
        ),
    ] = None,
    look: Annotated[
        str | None, typer.Option("--look", help="Ready-made look id; see `stagorix looks`.")
    ] = None,
    browser: Annotated[
        str | None,
        typer.Option("--browser-executable", help="Use this Chrome/Chromium instead of Remotion's."),
    ] = None,
) -> None:
    """Render every effect with sample content, to review the look of a theme."""
    from stagorix.render.showcase import render_showcase
    from stagorix.verify import VerifyError

    try:
        with console.status("Rendering showcase …"):
            path = render_showcase(out, theme, browser, footage, look)
    except (VerifyError, FileNotFoundError) as exc:
        console.print(f"[red]Showcase failed:[/] {exc}")
        raise typer.Exit(code=1) from exc
    console.print(f"[green]Done:[/] {path}")


@app.command("render")
def render_cmd(
    plan_file: Annotated[Path, typer.Argument(help="Edit plan JSON.", exists=True, dir_okay=False)],
    aspect: Annotated[str, typer.Option("--aspect", "-a", help="9:16 (vertical) or 16:9.")] = "9:16",
    quality: Annotated[
        str, typer.Option("--quality", "-q", help="draft (540p, 15 fps, fast) or final (−14 LUFS).")
    ] = "draft",
    out: Annotated[Path | None, typer.Option("--out", help="Output video.")] = None,
    browser: Annotated[
        str | None,
        typer.Option("--browser-executable", help="Use this Chrome/Chromium instead of Remotion's."),
    ] = None,
) -> None:
    """Render an edit plan over your footage: cuts, captions, effects and sound."""
    from stagorix.analysis.media import MediaError
    from stagorix.render.edit import Aspect, EditError, render_edit
    from stagorix.render.renderer import Quality
    from stagorix.verify import VerifyError

    try:
        a, q = Aspect(aspect), Quality(quality)
    except ValueError as exc:
        console.print(f"[red]{exc}[/]: aspect is 9:16 or 16:9, quality is draft or final")
        raise typer.Exit(code=1) from None
    target = out or Path("workspace") / "renders" / f"{plan_file.stem}-{a.value.replace(':', 'x')}-{q}.mp4"
    try:
        with console.status(f"Rendering {a} {q} …"):
            result = render_edit(plan_file, target, a, q, browser)
    except (EditError, MediaError, VerifyError) as exc:
        console.print(f"[red]Render failed:[/] {exc}")
        raise typer.Exit(code=1) from exc
    loud = f" · {result.lufs} LUFS" if result.lufs is not None else ""
    console.print(f"[green]Done[/] in {result.seconds:.0f}s ({result.renderer}{loud}): {result.path}")


@app.command()
def bench(
    video: Annotated[Path, typer.Argument(help="A talking-head recording.", exists=True, dir_okay=False)],
    seconds: Annotated[float, typer.Option("--seconds", min=5, help="Length of the clip to time.")] = 60,
    out: Annotated[Path, typer.Option("--out", help="Work folder.")] = Path("workspace/bench"),
    skip_transcript: Annotated[bool, typer.Option("--skip-transcript", help="Time without Whisper.")] = False,
    browser: Annotated[
        str | None,
        typer.Option("--browser-executable", help="Use this Chrome/Chromium instead of Remotion's."),
    ] = None,
) -> None:
    """Time analysis, draft and final render of the first 60 s of a recording on this machine."""
    from stagorix.analysis.media import MediaError
    from stagorix.bench import run_bench
    from stagorix.render.edit import EditError

    try:
        r = run_bench(video, out, seconds, ["--skip-transcript"] if skip_transcript else [], browser)
    except (EditError, MediaError, subprocess.CalledProcessError) as exc:
        console.print(f"[red]Bench failed:[/] {exc}")
        raise typer.Exit(code=1) from exc
    table = Table(title=f"Bench · {r.clip_seconds:g} s clip · {r.machine}")
    for col in ("Step", "Time", "× real time"):
        table.add_column(col)
    for label, t in (
        ("Analysis", r.analysis_seconds),
        ("Draft render", r.draft_seconds),
        ("Final render", r.final_seconds),
    ):
        table.add_row(label, f"{t:.0f} s", f"{t / r.clip_seconds:.1f}")
    table.add_row("Total", f"{r.total_minutes} min", "")
    console.print(table)
    for note in r.notes:
        console.print(f"[yellow]Note:[/] {note}")
    (out / "bench.json").write_text(r.model_dump_json(indent=2), encoding="utf-8")


@app.command()
def licenses(
    write_assets: Annotated[
        bool, typer.Option("--write-assets", help="Rewrite ASSETS.md from the catalogs.")
    ] = False,
    show_all: Annotated[
        bool, typer.Option("--all", help="List every dependency, not only problems.")
    ] = False,
) -> None:
    """Check that every installed dependency (Python and npm) has a permissive license."""
    from stagorix.licenses import ASSETS_FILE, NODE_MODULES, assets_markdown, npm_findings, python_findings

    if write_assets:
        ASSETS_FILE.write_text(assets_markdown(), encoding="utf-8")
        console.print(f"Wrote {ASSETS_FILE}")
    findings = python_findings()
    if NODE_MODULES.is_dir():
        findings += npm_findings()
    else:
        console.print("[yellow]render/node_modules not found: run `npm ci` in render/ to check npm too[/]")
    bad = [f for f in findings if not f.ok]
    table = Table(title=f"Dependency licenses · {len(findings)} packages, {len(bad)} to review")
    for col in ("Ecosystem", "Package", "Version", "License", "Note"):
        table.add_column(col)
    for f in findings if show_all else bad:
        style = "" if f.ok else "red"
        table.add_row(f.ecosystem, f.package, f.version, f.license or "(none)", f.note, style=style)
    if show_all or bad:
        console.print(table)
    else:
        console.print(f"[green]All {len(findings)} dependencies have a permissive or reviewed license.[/]")
    if bad:
        raise typer.Exit(code=1)


@app.command()
def looks(
    render: Annotated[bool, typer.Option("--render", help="Render every look into one reel video.")] = False,
    out: Annotated[Path, typer.Option("--out", help="Reel output.")] = Path("workspace/looks.mp4"),
) -> None:
    """List the ready-made looks; with --render, write a reel that shows each one."""
    from stagorix.render.looks import load_looks

    table = Table(title="Looks")
    for col in ("Id", "Name", "Feel", "Fonts", "Accent", "Captions", "Energy"):
        table.add_column(col)
    for lk in load_looks():
        fonts = lk.display_font if lk.display_font == lk.body_font else f"{lk.display_font} + {lk.body_font}"
        table.add_row(
            lk.id,
            lk.name,
            lk.description,
            fonts,
            f"[{lk.accent}]■[/] {lk.accent}",
            lk.caption_style,
            str(lk.energy),
        )
    console.print(table)
    console.print("Use one: stagorix showcase --look <id>")
    if render:
        from stagorix.render.showcase import render_showcase
        from stagorix.verify import VerifyError

        try:
            with console.status("Rendering the look reel …"):
                path = render_showcase(out, composition="LookReel")
        except VerifyError as exc:
            console.print(f"[red]Reel failed:[/] {exc}")
            raise typer.Exit(code=1) from exc
        console.print(f"[green]Done:[/] {path}")


@app.command()
def layouts(
    render: Annotated[
        bool, typer.Option("--render", help="Render every layout into one reel video.")
    ] = False,
    footage: Annotated[
        Path | None,
        typer.Option("--footage", help="Analysis folder (e.g. workspace/analysis/raw2) to use your video."),
    ] = None,
    look: Annotated[
        str | None, typer.Option("--look", help="Ready-made look id; see `stagorix looks`.")
    ] = None,
    out: Annotated[Path, typer.Option("--out", help="Reel output.")] = Path("workspace/layouts.mp4"),
) -> None:
    """List the layouts (how speaker and content share the frame); with --render, write a reel."""
    from stagorix.render.layouts import load_layouts

    table = Table(title="Layouts")
    for col in ("Id", "Name", "What it does", "Content", "Captions"):
        table.add_column(col)
    for lay in load_layouts():
        table.add_row(lay.id, lay.name, lay.description, lay.content, lay.captions)
    console.print(table)
    if render:
        from stagorix.render.showcase import render_showcase
        from stagorix.verify import VerifyError

        try:
            with console.status("Rendering the layout reel …"):
                path = render_showcase(out, footage=footage, look=look, composition="LayoutReel")
        except (VerifyError, FileNotFoundError) as exc:
            console.print(f"[red]Reel failed:[/] {exc}")
            raise typer.Exit(code=1) from exc
        console.print(f"[green]Done:[/] {path}")


@app.command()
def effects() -> None:
    """List the effect library with each effect's role and intensity."""
    from stagorix.render.motion import CATALOG

    table = Table(title="Effect library")
    for col in ("Effect", "Role", "Intensity", "Duration", "Component"):
        table.add_column(col)
    for spec in CATALOG.values():
        table.add_row(
            spec.id,
            str(spec.role),
            str(spec.intensity),
            f"{spec.min_seconds:g}–{spec.max_seconds:g}s",
            spec.component,
        )
    console.print(table)


@app.command("check-plan")
def check_plan_cmd(
    plan_file: Annotated[Path, typer.Argument(help="Edit plan JSON.", exists=True, dir_okay=False)],
    rules_file: Annotated[
        Path | None, typer.Option("--rules", help="Motion rules JSON (default rules if omitted).")
    ] = None,
) -> None:
    """Check an edit plan against the motion rules: hook, spacing, repeats, strong-effect budget, outro."""
    from stagorix.render.motion import EditPlan, MotionRules, Severity, check_plan

    plan = EditPlan.model_validate_json(plan_file.read_text(encoding="utf-8"))
    rules = (
        MotionRules.model_validate_json(rules_file.read_text(encoding="utf-8"))
        if rules_file
        else MotionRules()
    )
    found = check_plan(plan, rules)
    table = Table(title=f"Plan check · {plan_file.name} · {len(plan.effects)} effects · {plan.duration:g}s")
    for col in ("Time", "Severity", "Rule", "Message"):
        table.add_column(col)
    style = {Severity.ERROR: "red", Severity.WARNING: "yellow"}
    for v in found:
        table.add_row(f"{v.at:.1f}s", f"[{style[v.severity]}]{v.severity}[/]", v.rule, v.message)
    if found:
        console.print(table)
    errors = sum(v.severity is Severity.ERROR for v in found)
    warnings = len(found) - errors
    console.print(
        f"{errors} errors · {warnings} warnings" if found else "[green]Plan follows the motion rules.[/]"
    )
    if errors:
        raise typer.Exit(code=1)


@app.command()
def matte(
    source: Annotated[
        Path, typer.Argument(help="Video, or an analysis folder (uses its vertical.mp4).", exists=True)
    ],
    quality: Annotated[
        str, typer.Option("--quality", "-q", help="draft (fast, softer edges) or final (U²-Net, slow).")
    ] = "draft",
    plan_file: Annotated[
        Path | None,
        typer.Option("--plan", help="Edit plan; only the seconds of its speaker effects get a matte."),
    ] = None,
    out: Annotated[
        Path | None, typer.Option("--out", help="Output folder (default: next to the video).")
    ] = None,
) -> None:
    """Write person mattes for speaker effects (background blur/swap, glow, colour pop)."""
    from stagorix.analysis.matte import Quality, plan_ranges, write_mattes
    from stagorix.render.motion import EditPlan

    try:
        q = Quality(quality)
    except ValueError:
        console.print(f"[red]Unknown quality[/] '{quality}': use draft or final")
        raise typer.Exit(code=1) from None
    video = source / "vertical.mp4" if source.is_dir() else source
    target = out or video.parent / f"matte-{q}"
    ranges = None
    if plan_file:
        plan = EditPlan.model_validate_json(plan_file.read_text(encoding="utf-8"))
        ranges = plan_ranges(plan)
        if not ranges:
            console.print("[yellow]The plan has no speaker effects; nothing to do.[/]")
            return
    try:
        with console.status(f"Writing {q} mattes …"):
            result = write_mattes(video, target, q, ranges)
    except RuntimeError as exc:  # MediaError included
        console.print(f"[red]Matte failed:[/] {exc}")
        raise typer.Exit(code=1) from exc
    spans = ", ".join(f"{a:.1f}–{b:.1f}s" for a, b in result.ranges)
    console.print(f"[green]{result.written} mattes[/] ({result.model}, {spans}) in {target}")


@sounds_app.command("list")
def sounds_list(
    category: Annotated[
        str | None, typer.Option("--category", "-c", help="Show the sounds of one category.")
    ] = None,
) -> None:
    """Sounds by category, with each pack's author and license."""
    from stagorix.assets.sounds import load_catalog

    cat = load_catalog()
    if category:
        if category not in cat.categories:
            console.print(f"[red]Unknown category[/] '{category}'. Categories: {', '.join(cat.categories)}")
            raise typer.Exit(code=1)
        table = Table(title=f"Sounds · {cat.categories[category].name}")
        for col in ("Id", "Seconds", "Pack", "License"):
            table.add_column(col)
        for snd in (x for x in cat.sounds if x.category == category):
            table.add_row(snd.id, f"{snd.seconds:.2f}", cat.packs[snd.pack].name, cat.packs[snd.pack].license)
        console.print(table)
        return
    table = Table(title=f"Sound library · {len(cat.sounds)} sounds")
    for col in ("Category", "Id", "Sounds", "Mix level"):
        table.add_column(col)
    for cid, c in cat.categories.items():
        n = sum(x.category == cid for x in cat.sounds)
        table.add_row(c.name, cid, str(n), f"{c.gain:.2f}")
    console.print(table)
    for p in cat.packs.values():
        console.print(f"• {p.name} — {p.author}, [bold]{p.license}[/], {p.source}")
    used = {k: v.sound for k, v in cat.effects.items() if v}
    console.print("Effect sounds: " + ", ".join(f"{k} → {v}" for k, v in used.items()))


@sounds_app.command("build")
def sounds_build(
    synth_only: Annotated[
        bool, typer.Option("--synth-only", help="Only the synthesized sounds; no download.")
    ] = False,
) -> None:
    """Write every sound to render/public/sounds (downloads CC0 packs once, checks sha256)."""
    from stagorix.assets.sounds import OUT_DIR, build

    with console.status("Building sounds …"):
        report = build(synth_only=synth_only)
    console.print(f"[green]{report.built} sounds[/] in {OUT_DIR} ({report.downloaded} from CC0 packs)")
    for line in report.skipped:
        console.print(f"[yellow]skipped[/] {line}")
    if report.skipped and not synth_only:
        raise typer.Exit(code=1)


@sounds_app.command("reel")
def sounds_reel(
    category: Annotated[str | None, typer.Option("--category", "-c", help="Only this category.")] = None,
    out: Annotated[Path, typer.Option("--out", help="Reel output.")] = Path("workspace/sounds.mp4"),
) -> None:
    """Render a video that plays each sound with its name and license, to listen and pick."""
    from stagorix.assets.sounds import load_catalog
    from stagorix.render.showcase import render_showcase
    from stagorix.verify import VerifyError

    cat = load_catalog()
    ids = [x.id for x in cat.sounds if category is None or x.category == category]
    if not ids:
        console.print(f"[red]No sounds[/] in category '{category}'")
        raise typer.Exit(code=1)
    try:
        with console.status(f"Rendering {len(ids)} sounds …"):
            path = render_showcase(out, composition="SoundReel", props={"sounds": ids})
    except VerifyError as exc:
        console.print(f"[red]Reel failed:[/] {exc}")
        raise typer.Exit(code=1) from exc
    console.print(f"[green]Done:[/] {path}")


@app.command()
def run(
    mode: Annotated[Mode, typer.Argument(help="Input mode.")],
    brand: Annotated[str, typer.Option("--brand", "-b", help="Brand profile slug.")],
    source: Annotated[
        str | None, typer.Option("--input", "-i", help="Input video (edit, polish, clip).")
    ] = None,
) -> None:
    """Produce a video for a brand. Nothing is published without approval."""
    phase = {Mode.NEWS: "5", Mode.EDIT: "8.1", Mode.POLISH: "8.1", Mode.CLIP: "8.2"}[mode]
    _planned(f"'{mode}' mode", phase)


@app.command()
def panel() -> None:
    """Open the control panel on localhost."""
    _planned("The control panel", "6")


@brand_app.command("list")
def brand_list() -> None:
    """List brand profiles."""
    _planned("Brand profiles", "4.1")


@brand_app.command("new")
def brand_new() -> None:
    """Create a brand profile with the setup wizard."""
    _planned("The brand setup wizard", "4.2")


@models_app.command("list")
def models_list() -> None:
    """Show known models, their license and whether they are downloaded."""
    from stagorix import models

    table = Table(title=f"Models · {models.models_dir()}")
    for col in ("Kind", "Name", "Size", "License", "Source", "Downloaded"):
        table.add_column(col)
    for m in models.WHISPER_MODELS.values():
        default = " (default)" if m.name == models.DEFAULT_WHISPER else ""
        here = "[green]yes[/]" if models.is_downloaded(m.name) else "no"
        table.add_row("whisper", m.name + default, f"{m.size_mb} MB", m.license, m.repo, here)
    y = models.YUNET
    here = "[green]yes[/]" if models.yunet_path().exists() else "no"
    table.add_row("face", y.name, "<1 MB", y.license, y.repo, here)
    u = models.U2NET
    here = "[green]yes[/]" if models.u2net_path().exists() else "no"
    table.add_row("cutout", u.name, f"{u.size_mb} MB", u.license, u.repo, here)
    f = models.SELFIE
    here = "[green]yes[/]" if models.selfie_path().exists() else "no"
    table.add_row("matte (draft)", f.name, "<1 MB", f.license, f.repo, here)
    console.print(table)


@models_app.command("download")
def models_download(name: Annotated[str, typer.Argument(help="Whisper model name, e.g. small.")]) -> None:
    """Download a model now instead of on first use."""
    from stagorix import models

    if name not in models.WHISPER_MODELS:
        console.print(f"[red]Unknown model '{name}'.[/] Known: {', '.join(models.WHISPER_MODELS)}")
        raise typer.Exit(code=1)
    info = models.WHISPER_MODELS[name]
    console.print(f"Downloading whisper/{name} (~{info.size_mb} MB, {info.license}) from {info.repo} …")
    path = models.download_whisper(name)
    console.print(f"[green]Done:[/] {path}")


def _print_flubs(report) -> None:  # type: ignore[no-untyped-def]
    table = Table(title=f"Flubs · {report.source} · approve from {report.approve_from:.0%}")
    for col in ("#", "Time", "Kind", "Words", "Confidence", "Action", "Approved", "Detail"):
        table.add_column(col)
    for i, f in enumerate(report.flubs, 1):
        action = f"{f.action} → {f.keep}s" if f.keep else str(f.action)
        approved = "[green]yes[/]" if f.approved else "[dim]no[/]"
        table.add_row(
            str(i),
            f"{f.start:.1f}–{f.end:.1f}s",
            str(f.kind),
            f.text,
            f"{f.confidence:.0%}",
            action,
            approved,
            f.detail,
        )
    console.print(table)


@app.command()
def flubs(
    transcript_file: Annotated[
        Path, typer.Argument(help="transcript.json from `stagorix analyze`.", exists=True, dir_okay=False)
    ],
    out: Annotated[
        Path | None,
        typer.Option("--out", help="Where to write flubs.json (default: next to the transcript)."),
    ] = None,
    review: Annotated[
        bool, typer.Option("--review", help="Approve or reject each edit in the terminal.")
    ] = False,
) -> None:
    """Find hesitations, stretched words, restarts and long pauses in a transcript. Nothing is cut.

    Running it again starts from fresh suggestions; use --review to set your own choices.
    """
    from stagorix.analysis.flubs import detect_flubs
    from stagorix.analysis.models import FlubAction, Transcript

    transcript = Transcript.model_validate_json(transcript_file.read_text(encoding="utf-8"))
    report = detect_flubs(transcript)
    target = out or transcript_file.with_name("flubs.json")
    _print_flubs(report)
    if review:
        console.print("Enter keeps the suggestion shown in capitals (Y/n = suggested, y/N = not suggested).")
        for i, f in enumerate(report.flubs, 1):
            if f.action is FlubAction.REVIEW:
                continue
            action = f"{f.action} → {f.keep}s" if f.keep else str(f.action)
            f.approved = typer.confirm(
                f"#{i} {f.start:.1f}–{f.end:.1f}s {f.kind} '{f.text}' → {action}?", default=f.approved
            )
        listen = [f"{f.start:.1f}s '{f.text}'" for f in report.flubs if f.action is FlubAction.REVIEW]
        if listen:
            console.print(f"[yellow]Listen yourself (not edited automatically):[/] {', '.join(listen)}")
    target.write_text(report.model_dump_json(indent=2), encoding="utf-8")
    approved = sum(f.approved and f.action is not FlubAction.REVIEW for f in report.flubs)
    console.print(f"{len(report.flubs)} found · {approved} edits approved → {target}")


@app.command()
def cut(
    source: Annotated[Path, typer.Argument(help="Video to cut (original or vertical.mp4).", exists=True)],
    flubs_file: Annotated[
        Path | None,
        typer.Option("--flubs", help="flubs.json (default: workspace/analysis/<name>/flubs.json)."),
    ] = None,
    out: Annotated[
        Path | None, typer.Option("--out", help="Preview file (default: next to flubs.json).")
    ] = None,
) -> None:
    """Write a preview with the approved flub edits applied. The source is never changed."""
    from stagorix.analysis.cut import render_preview
    from stagorix.analysis.media import MediaError
    from stagorix.analysis.models import FlubReport

    flubs_path = flubs_file or Path("workspace") / "analysis" / source.stem / "flubs.json"
    if not flubs_path.exists():
        console.print(f"[red]{flubs_path} not found.[/] Run `stagorix flubs <transcript.json>` first.")
        raise typer.Exit(code=1)
    report = FlubReport.model_validate_json(flubs_path.read_text(encoding="utf-8"))
    target = out or flubs_path.with_name("preview.mp4")
    try:
        with console.status("Rendering preview …"):
            plan = render_preview(source, report, target)
    except MediaError as exc:
        console.print(f"[red]Preview failed:[/] {exc}")
        raise typer.Exit(code=1) from exc
    after = plan.duration - plan.removed
    console.print(
        f"{plan.edits} edits · {plan.duration:.1f}s → {after:.1f}s (−{plan.removed:.1f}s) → {target}"
    )


@app.command()
def analyze(
    source: Annotated[Path, typer.Argument(help="Input video or audio file.", exists=True, dir_okay=False)],
    language: Annotated[
        str | None,
        typer.Option("--language", "-l", help="Spoken language code, e.g. en. Detected if omitted."),
    ] = None,
    whisper_model: Annotated[str, typer.Option("--whisper-model", help="Whisper model size.")] = "small",
    out: Annotated[Path | None, typer.Option("--out", help="Output folder.")] = None,
    skip_transcript: Annotated[bool, typer.Option("--skip-transcript", help="Skip transcription.")] = False,
    skip_framing: Annotated[
        bool, typer.Option("--skip-framing", help="Skip face tracking, 9:16 crop and cutout.")
    ] = False,
    cutout_seconds: Annotated[
        float,
        typer.Option("--cutout-seconds", min=0, help="Seconds of person cutout from the start; 0 skips."),
    ] = 3.0,
    skip_voice: Annotated[bool, typer.Option("--skip-voice", help="Skip voice clean-up.")] = False,
) -> None:
    """Analyze a video: transcript, face tracking, 9:16 cut, person cutout and voice clean-up."""
    import time

    from rich.progress import BarColumn, Progress, TextColumn, TimeElapsedColumn

    from stagorix import models
    from stagorix.analysis.media import MediaError

    out_dir = out or Path("workspace") / "analysis" / source.stem
    out_dir.mkdir(parents=True, exist_ok=True)
    table = Table(title=f"Analysis · {source.name}")
    for col in ("Step", "Result", "Time", "Detail"):
        table.add_column(col)
    failed = False

    def run_step(label: str, fn) -> object | None:  # type: ignore[no-untyped-def]
        nonlocal failed
        start = time.perf_counter()
        try:
            with Progress(TextColumn(label), BarColumn(), TimeElapsedColumn(), console=console) as bar:
                task = bar.add_task(label, total=1.0)
                result = fn(lambda f: bar.update(task, completed=f))
        except Exception as exc:  # shown in the table, never swallowed (principle 3)
            failed = True
            kind = "" if isinstance(exc, MediaError | ValueError) else f"{type(exc).__name__}: "
            table.add_row(label, "[red]fail[/]", f"{time.perf_counter() - start:.1f}s", f"{kind}{exc}")
            return None
        return result, time.perf_counter() - start

    if not skip_transcript:
        from stagorix.analysis.transcribe import transcribe

        if whisper_model in models.WHISPER_MODELS and not models.is_downloaded(whisper_model):
            info = models.WHISPER_MODELS[whisper_model]
            size = f"~{info.size_mb} MB, {info.license}"
            console.print(f"[yellow]First use:[/] downloading whisper/{whisper_model} ({size}).")
        done = run_step(
            "Transcript",
            lambda p: transcribe(source, model=whisper_model, language=language, on_progress=p),
        )
        if done:
            transcript, seconds = done
            (out_dir / "transcript.json").write_text(transcript.model_dump_json(indent=2), encoding="utf-8")
            lang = f"{transcript.language} ({'detected' if transcript.language_detected else 'given'})"
            detail = (
                f"{len(transcript.words)} words · {transcript.duration:.1f}s · {lang} · {transcript.model}"
                " → transcript.json"
            )
            table.add_row("Transcript", "[green]ok[/]", f"{seconds:.1f}s", detail)

            from stagorix.analysis.flubs import detect_flubs

            done = run_step("Flubs", lambda p: detect_flubs(transcript))
            if done:
                report, seconds = done
                (out_dir / "flubs.json").write_text(report.model_dump_json(indent=2), encoding="utf-8")
                approved = sum(f.approved for f in report.flubs)
                detail = f"{len(report.flubs)} found · {approved} pre-approved → flubs.json"
                table.add_row("Flubs", "[green]ok[/]", f"{seconds:.1f}s", detail)

    if not skip_framing:
        from stagorix.analysis.framing import render_vertical, track_faces

        done = run_step("Face tracking", lambda p: track_faces(source, on_progress=p))
        if done:
            track, seconds = done
            (out_dir / "face_track.json").write_text(track.model_dump_json(), encoding="utf-8")
            status = "[green]ok[/]" if track.face_ratio >= 0.5 else "[yellow]warn[/]"
            note = "" if track.face_ratio >= 0.5 else " · few faces found, crop stays near centre"
            detail = f"face in {track.face_ratio:.0%} of sampled frames{note} → face_track.json"
            table.add_row("Face tracking", status, f"{seconds:.1f}s", detail)
            done = run_step(
                "Vertical 9:16", lambda p: render_vertical(source, track, out_dir / "vertical.mp4", p)
            )
            if done:
                _, seconds = done
                table.add_row("Vertical 9:16", "[green]ok[/]", f"{seconds:.1f}s", "1080×1920 → vertical.mp4")
                if cutout_seconds > 0:
                    from stagorix.analysis.cutout import cut_out

                    if not models.u2net_path().exists():
                        size = f"~{models.U2NET.size_mb} MB, {models.U2NET.license}"
                        console.print(f"[yellow]First use:[/] downloading {models.U2NET.name} ({size}).")
                    done = run_step(
                        "Person cutout",
                        lambda p: cut_out(out_dir / "vertical.mp4", out_dir / "cutout", cutout_seconds, p),
                    )
                    if done:
                        cutout, seconds = done
                        (out_dir / "cutout.json").write_text(
                            cutout.model_dump_json(indent=2), encoding="utf-8"
                        )
                        per_frame = seconds / cutout.frames if cutout.frames else 0
                        status = "[green]ok[/]" if cutout.person_ratio >= 0.05 else "[yellow]warn[/]"
                        note = "" if cutout.person_ratio >= 0.05 else " · no person found"
                        detail = (
                            f"{cutout.frames} frames · {per_frame:.2f}s/frame"
                            f" · person {cutout.person_ratio:.0%}"
                            f"{note} → cutout/"
                        )
                        table.add_row("Person cutout", status, f"{seconds:.1f}s", detail)

    if not skip_voice:
        from stagorix.analysis.voice import clean_voice

        done = run_step("Voice clean-up", lambda p: clean_voice(source, out_dir / "voice.wav"))
        if done:
            voice, seconds = done
            (out_dir / "voice.json").write_text(voice.model_dump_json(indent=2), encoding="utf-8")
            detail = f"{voice.lufs_before} → {voice.lufs_after} LUFS (target {voice.target_lufs}) → voice.wav"
            table.add_row("Voice clean-up", "[green]ok[/]", f"{seconds:.1f}s", detail)

    console.print(table)
    console.print(f"Output: {out_dir}")
    if failed:
        raise typer.Exit(code=1)
