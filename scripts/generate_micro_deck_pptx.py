#!/usr/bin/env python3
"""
Generate the Darwin 5-minute micro deck as a .pptx (3 slides).

Usage:
  # 1) Install dependency (one-time):
  python3 -m pip install --upgrade python-pptx
  # 2) Put screenshots into darwin-multi-agent/deck-assets/ with the exact names:
  #    SS1-A.png  (Stats Dashboard top, full-width)
  #    SS2-B.png  (Signals charts view)  [optional]
  # 3) Run:
  python3 scripts/generate_micro_deck_pptx.py --assets ./deck-assets --out ./Darwin_Hackathon_5min.pptx

Notes:
  - This script intentionally produces a minimal, high-contrast deck optimized for a 5-minute demo.
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path


def _require_file(path: Path, friendly_name: str) -> Path:
    if not path.exists():
        raise FileNotFoundError(
            f"Missing required asset: {friendly_name}\n"
            f"Expected: {path}\n\n"
            f"Put your screenshots into the assets folder with the exact filenames."
        )
    return path


def _try_file(path: Path) -> Path | None:
    return path if path.exists() else None


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Darwin hackathon micro deck (.pptx)")
    parser.add_argument("--assets", required=True, help="Path to assets folder (screenshots)")
    parser.add_argument("--out", required=True, help="Output .pptx path")
    parser.add_argument(
        "--single-slide",
        type=int,
        choices=[1, 2, 3],
        default=None,
        help="If set, generate a deck containing only slide 1/2/3 (useful for previews).",
    )
    args = parser.parse_args()

    assets_dir = Path(args.assets).expanduser().resolve()
    out_path = Path(args.out).expanduser().resolve()

    ss1a = _require_file(assets_dir / "SS1-A.png", "SS1-A (Stats Dashboard top)")
    ss2b = _try_file(assets_dir / "SS2-B.png")  # optional

    # Import here so the error message is clearer if the dependency is missing.
    try:
        from pptx import Presentation
        from pptx.dml.color import RGBColor
        from pptx.enum.shapes import MSO_AUTO_SHAPE_TYPE
        from pptx.enum.text import PP_ALIGN
        from pptx.util import Inches, Pt
    except Exception as e:
        raise RuntimeError(
            "Missing dependency: python-pptx\n\n"
            "Install it with:\n"
            "  python3 -m pip install --upgrade python-pptx\n"
        ) from e

    prs = Presentation()

    # Set widescreen 16:9 (13.333in × 7.5in)
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # Theme-ish colors
    BG = RGBColor(7, 14, 29)          # near #070e1d
    SURFACE = RGBColor(16, 26, 44)    # near #101a2c
    TEXT = RGBColor(241, 245, 249)    # #f1f5f9
    MUTED = RGBColor(148, 163, 184)   # #94a3b8
    PRIMARY = RGBColor(99, 102, 241)  # #6366f1

    def add_left_panel(slide, width_in=7.2):
        panel = slide.shapes.add_shape(
            MSO_AUTO_SHAPE_TYPE.RECTANGLE, Inches(0), Inches(0), Inches(width_in), prs.slide_height
        )
        panel.fill.solid()
        panel.fill.fore_color.rgb = BG
        panel.fill.transparency = 0.18
        panel.line.fill.background()
        return panel

    # -------------------------
    # Slide 1: Title (SS1-A bg) — polished “brand + tagline” layout
    # -------------------------
    def build_slide_1():
        slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank
        # Premium layout: elegant divider, refined typography, beautiful frame
        bg = slide.background
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG

        # Narrower left panel with subtle transparency
        left_panel = add_left_panel(slide, width_in=5.8)
        left_panel.fill.transparency = 0.12  # more subtle

        # Elegant vertical divider line (subtle accent)
        divider = slide.shapes.add_shape(MSO_AUTO_SHAPE_TYPE.RECTANGLE, Inches(5.78), Inches(0.5), Inches(0.04), Inches(6.0))
        divider.fill.solid()
        divider.fill.fore_color.rgb = RGBColor(30, 35, 60)  # subtle dark accent
        divider.fill.transparency = 0.6
        divider.line.fill.background()

        # Left side branding (premium typography with better spacing)
        title_box = slide.shapes.add_textbox(Inches(0.9), Inches(1.3), Inches(4.7), Inches(3.6))
        tf = title_box.text_frame
        tf.clear()
        tf.word_wrap = True

        # Title with better spacing
        p = tf.paragraphs[0]
        p.space_after = Pt(8)
        run = p.add_run()
        run.text = "🧬 Darwin"
        run.font.name = "Inter"
        run.font.size = Pt(68)
        run.font.bold = True
        run.font.color.rgb = TEXT

        # Subtitle
        p2 = tf.add_paragraph()
        p2.space_before = Pt(4)
        p2.space_after = Pt(16)
        run2 = p2.add_run()
        run2.text = "Evolution Engine for UX"
        run2.font.name = "Inter"
        run2.font.size = Pt(32)
        run2.font.bold = True
        run2.font.color.rgb = MUTED

        # Workflow (more prominent)
        p3 = tf.add_paragraph()
        p3.space_before = Pt(8)
        p3.space_after = Pt(12)
        run3 = p3.add_run()
        run3.text = "Signals → Patch → Approve → PR"
        run3.font.name = "Inter"
        run3.font.size = Pt(28)
        run3.font.bold = True
        run3.font.color.rgb = PRIMARY

        # Benefit statement
        p4 = tf.add_paragraph()
        p4.space_before = Pt(4)
        run4 = p4.add_run()
        run4.text = "Approval-first automation — you stay in control."
        run4.font.name = "Inter"
        run4.font.size = Pt(21)
        run4.font.color.rgb = TEXT

        # Footer (refined)
        footer = slide.shapes.add_textbox(Inches(0.9), Inches(6.8), Inches(4.7), Inches(0.5))
        ft = footer.text_frame
        ft.clear()
        pf = ft.paragraphs[0]
        pf.alignment = PP_ALIGN.LEFT
        rf = pf.add_run()
        rf.text = "NitroStack Studio + PostHog + FastAPI + MongoDB + GitHub"
        rf.font.name = "Inter"
        rf.font.size = Pt(15)
        rf.font.color.rgb = RGBColor(100, 116, 139)  # slightly lighter muted (slate-500)

        # Right-side screenshot with PREMIUM frame (elegant, refined)
        frame_x = Inches(6.1)
        frame_y = Inches(0.75)
        frame_w = Inches(7.0)
        frame_h = Inches(6.0)

        # Deep shadow (for depth) - minimal corner radius to match screenshot
        shadow = slide.shapes.add_shape(
            MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE, frame_x + Inches(0.12), frame_y + Inches(0.12), frame_w, frame_h
        )
        shadow.adjustments[0] = 0.05  # very minimal corner radius to match screenshot's square corners
        shadow.fill.solid()
        shadow.fill.fore_color.rgb = RGBColor(0, 0, 0)
        shadow.fill.transparency = 0.85
        shadow.line.fill.background()

        # Main frame (elegant dark surface with minimal corner radius to match screenshot)
        frame = slide.shapes.add_shape(
            MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE, frame_x, frame_y, frame_w, frame_h
        )
        # Very minimal corner radius (0.05) - almost square to match screenshot's square corners
        frame.adjustments[0] = 0.05
        frame.fill.solid()
        frame.fill.fore_color.rgb = RGBColor(15, 23, 42)  # slightly lighter than SURFACE
        frame.fill.transparency = 0.08
        # Thin border (elegant)
        frame.line.color.rgb = RGBColor(50, 55, 80)  # subtle dark border
        frame.line.width = Pt(0.5)

        # Inner subtle glow (very refined) - matching minimal corner radius
        glow = slide.shapes.add_shape(
            MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE, frame_x + Inches(0.04), frame_y + Inches(0.04), frame_w - Inches(0.08), frame_h - Inches(0.08)
        )
        glow.adjustments[0] = 0.05  # matching minimal corner radius
        glow.fill.solid()
        glow.fill.fore_color.rgb = PRIMARY
        glow.fill.transparency = 0.95
        glow.line.fill.background()

        # Screenshot (positioned to respect rounded frame corners, no label)
        # Slightly more padding to ensure screenshot content respects the rounded corners
        pic_x = frame_x + Inches(0.12)  # padding from frame
        pic_y = frame_y + Inches(0.12)  # padding from frame
        pic_w = frame_w - Inches(0.24)   # padding on both sides
        pic_h = frame_h - Inches(0.24)   # padding top/bottom (no label space needed)
        pic = slide.shapes.add_picture(str(ss1a), pic_x, pic_y, width=pic_w, height=pic_h)
        try:
            # Minimal crop - only remove very small margins to avoid cropping important text
            pic.crop_left = 0.02   # minimal crop
            pic.crop_right = 0.01  # minimal crop
            pic.crop_top = 0.0     # keep as is
            pic.crop_bottom = 0.03 # reduced from 0.08 to preserve more bottom content
        except Exception:
            pass

        # Label removed as requested
        return slide

    # -------------------------
    # Slide 2: Market problem
    # -------------------------
    def build_slide_2():
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        bg = slide.background
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG

        # Left panel with subtle transparency
        left_panel = add_left_panel(slide, width_in=7.2)
        left_panel.fill.transparency = 0.12

        # Elegant vertical divider line (subtle accent)
        divider = slide.shapes.add_shape(MSO_AUTO_SHAPE_TYPE.RECTANGLE, Inches(7.18), Inches(0.5), Inches(0.04), Inches(6.0))
        divider.fill.solid()
        divider.fill.fore_color.rgb = RGBColor(30, 35, 60)  # subtle dark accent
        divider.fill.transparency = 0.6
        divider.line.fill.background()

        # Headline (refined typography)
        heading = slide.shapes.add_textbox(Inches(0.9), Inches(0.9), Inches(6.2), Inches(1.8))
        ht = heading.text_frame
        ht.clear()
        ph = ht.paragraphs[0]
        ph.space_after = Pt(12)
        rh = ph.add_run()
        rh.text = "The gap"
        rh.font.name = "Inter"
        rh.font.size = Pt(24)
        rh.font.color.rgb = MUTED

        ph2 = ht.add_paragraph()
        ph2.space_before = Pt(8)
        ph2.space_after = Pt(40)  # significantly increased space after headline to prevent overlap
        rh2 = ph2.add_run()
        rh2.text = "Insights → PR is still manual."
        rh2.font.name = "Inter"
        rh2.font.size = Pt(44)
        rh2.font.bold = True
        rh2.font.color.rgb = TEXT

        # Premium bullet card (elegant frame with subtle border) - moved much further down to avoid overlap
        card_x = Inches(0.9)
        card_y = Inches(3.15)  # moved much further down to create clear gap (was 2.95)
        card_w = Inches(6.0)
        card_h = Inches(3.0)

        # Card shadow (subtle depth)
        card_shadow = slide.shapes.add_shape(MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE, card_x + Inches(0.06), card_y + Inches(0.06), card_w, card_h)
        card_shadow.adjustments[0] = 0.12
        card_shadow.fill.solid()
        card_shadow.fill.fore_color.rgb = RGBColor(0, 0, 0)
        card_shadow.fill.transparency = 0.8
        card_shadow.line.fill.background()

        # Main card (elegant)
        card = slide.shapes.add_shape(MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE, card_x, card_y, card_w, card_h)
        card.adjustments[0] = 0.12
        card.fill.solid()
        card.fill.fore_color.rgb = SURFACE
        card.fill.transparency = 0.08
        # Subtle border
        card.line.color.rgb = RGBColor(50, 55, 80)
        card.line.width = Pt(0.5)

        # Bullets (refined spacing) - adjusted to match new card position
        bullets = slide.shapes.add_textbox(Inches(1.25), Inches(3.35), Inches(5.3), Inches(2.7))
        bt = bullets.text_frame
        bt.clear()
        bt.word_wrap = True

        lines = [
            ("Analytics shows ", "what happened"),
            ("Teams still do ", "root cause + patch"),
            ("Teams need a ", "human approval gate"),
        ]
        for i, (a, b) in enumerate(lines):
            para = bt.paragraphs[0] if i == 0 else bt.add_paragraph()
            para.space_after = Pt(8)
            para.font.name = "Inter"
            para.font.size = Pt(27)
            para.font.color.rgb = TEXT
            para.text = f"• {a}{b}"

        # Right-side "Days → Minutes" (clean, no card - just text)
        metric_x = Inches(7.6)
        metric_y = Inches(2.7)
        metric_w = Inches(5.5)
        metric_h = Inches(3.0)

        # No card background - just clean text
        metric = slide.shapes.add_textbox(metric_x, metric_y, metric_w, metric_h)
        mt = metric.text_frame
        mt.clear()
        m1 = mt.paragraphs[0]
        m1.alignment = PP_ALIGN.LEFT
        m1.space_after = Pt(12)
        r1 = m1.add_run()
        r1.text = "Days → Minutes"
        r1.font.name = "Inter"
        r1.font.size = Pt(48)
        r1.font.bold = True
        r1.font.color.rgb = PRIMARY

        m2 = mt.add_paragraph()
        m2.space_after = Pt(8)
        r2 = m2.add_run()
        r2.text = "From friction signal to reviewable PR"
        r2.font.name = "Inter"
        r2.font.size = Pt(23)
        r2.font.color.rgb = TEXT

        m3 = mt.add_paragraph()
        r3 = m3.add_run()
        r3.text = "…without skipping human review"
        r3.font.name = "Inter"
        r3.font.size = Pt(19)
        r3.font.color.rgb = MUTED
        return slide

    # -------------------------
    # Slide 3: Architecture
    # -------------------------
    def build_slide_3():
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        bg = slide.background
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG

        # Narrower left panel to give more space to screenshot (moved left)
        left_panel = add_left_panel(slide, width_in=6.3)  # further reduced to create gap
        left_panel.fill.transparency = 0.12

        # Elegant vertical divider line (moved left to match new panel)
        divider = slide.shapes.add_shape(MSO_AUTO_SHAPE_TYPE.RECTANGLE, Inches(6.28), Inches(0.5), Inches(0.04), Inches(6.0))
        divider.fill.solid()
        divider.fill.fore_color.rgb = RGBColor(30, 35, 60)
        divider.fill.transparency = 0.6
        divider.line.fill.background()

        # Heading (refined typography, centered vertically, moved left to match card)
        heading = slide.shapes.add_textbox(Inches(0.6), Inches(1.1), Inches(5.5), Inches(1.4))
        ht = heading.text_frame
        ht.clear()
        ph = ht.paragraphs[0]
        ph.space_after = Pt(12)
        rh = ph.add_run()
        rh.text = "How it works"
        rh.font.name = "Inter"
        rh.font.size = Pt(24)
        rh.font.color.rgb = MUTED

        ph2 = ht.add_paragraph()
        ph2.space_before = Pt(8)
        ph2.space_after = Pt(35)  # adjusted for better centering
        rh2 = ph2.add_run()
        rh2.text = "From signal to PR"
        rh2.font.name = "Inter"
        rh2.font.size = Pt(42)
        rh2.font.bold = True
        rh2.font.color.rgb = TEXT

        # Premium flow card (increased height, centered, moved further left for more gap)
        card_x = Inches(0.6)   # moved further left from 0.7 to create more gap with divider
        card_y = Inches(2.9)   # moved up slightly for better centering
        card_w = Inches(5.5)
        card_h = Inches(2.4)   # increased height from 1.9 to 2.4

        # Card shadow (subtle depth)
        card_shadow = slide.shapes.add_shape(MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE, card_x + Inches(0.06), card_y + Inches(0.06), card_w, card_h)
        card_shadow.adjustments[0] = 0.12
        card_shadow.fill.solid()
        card_shadow.fill.fore_color.rgb = RGBColor(0, 0, 0)
        card_shadow.fill.transparency = 0.8
        card_shadow.line.fill.background()

        # Main card (elegant)
        flow_card = slide.shapes.add_shape(MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE, card_x, card_y, card_w, card_h)
        flow_card.adjustments[0] = 0.12
        flow_card.fill.solid()
        flow_card.fill.fore_color.rgb = SURFACE
        flow_card.fill.transparency = 0.08
        # Subtle border
        flow_card.line.color.rgb = RGBColor(50, 55, 80)
        flow_card.line.width = Pt(0.5)

        # Flow text (increased size, better spacing, centered in taller card, moved left to match card)
        flow = slide.shapes.add_textbox(Inches(0.9), Inches(3.1), Inches(4.9), Inches(2.0))
        ft = flow.text_frame
        ft.clear()
        ft.word_wrap = True
        pf = ft.paragraphs[0]
        pf.alignment = PP_ALIGN.LEFT
        pf.space_after = Pt(6)
        rf = pf.add_run()
        rf.text = "PostHog → Watcher / Analyst / Engineer → MongoDB → FastAPI → Nitro Studio → GitHub PR"
        rf.font.name = "Inter"
        rf.font.size = Pt(24)  # increased from 21 to 24
        rf.font.color.rgb = TEXT

        # Caption removed as requested

        # Right-side signals snapshot (matching Slide 1 premium frame style, moved right for full visibility)
        if ss2b:
            frame_x = Inches(6.7)  # moved right to ensure full visibility
            frame_y = Inches(0.75)
            frame_w = Inches(6.5)  # slightly wider to show more
            frame_h = Inches(6.0)

            # Deep shadow (for depth)
            shadow = slide.shapes.add_shape(
                MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE, frame_x + Inches(0.12), frame_y + Inches(0.12), frame_w, frame_h
            )
            shadow.adjustments[0] = 0.05  # minimal corner radius matching Slide 1
            shadow.fill.solid()
            shadow.fill.fore_color.rgb = RGBColor(0, 0, 0)
            shadow.fill.transparency = 0.85
            shadow.line.fill.background()

            # Main frame (elegant dark surface)
            frame = slide.shapes.add_shape(
                MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE, frame_x, frame_y, frame_w, frame_h
            )
            frame.adjustments[0] = 0.05  # minimal corner radius matching Slide 1
            frame.fill.solid()
            frame.fill.fore_color.rgb = RGBColor(15, 23, 42)
            frame.fill.transparency = 0.08
            # Thin border (elegant)
            frame.line.color.rgb = RGBColor(50, 55, 80)
            frame.line.width = Pt(0.5)

            # Inner subtle glow (very refined)
            glow = slide.shapes.add_shape(
                MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE, frame_x + Inches(0.04), frame_y + Inches(0.04), frame_w - Inches(0.08), frame_h - Inches(0.08)
            )
            glow.adjustments[0] = 0.05  # matching minimal corner radius
            glow.fill.solid()
            glow.fill.fore_color.rgb = PRIMARY
            glow.fill.transparency = 0.95
            glow.line.fill.background()

            # Screenshot (perfectly fitted, matching Slide 1 style)
            pic_x = frame_x + Inches(0.08)
            pic_y = frame_y + Inches(0.08)
            pic_w = frame_w - Inches(0.16)
            pic_h = frame_h - Inches(0.16)
            pic = slide.shapes.add_picture(str(ss2b), pic_x, pic_y, width=pic_w, height=pic_h)
            try:
                # Minimal crop - only remove very small margins
                pic.crop_left = 0.02
                pic.crop_right = 0.01
                pic.crop_top = 0.0
                pic.crop_bottom = 0.03
            except Exception:
                pass

            # Label removed (matching Slide 1 style)
        return slide

    # Build slides according to selection
    if args.single_slide == 1:
        build_slide_1()
    elif args.single_slide == 2:
        build_slide_2()
    elif args.single_slide == 3:
        build_slide_3()
    else:
        build_slide_1()
        build_slide_2()
        build_slide_3()

    # Ensure output directory exists
    out_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(out_path))
    print(f"✅ Wrote deck: {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

