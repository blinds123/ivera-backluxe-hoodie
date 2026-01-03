#!/usr/bin/env python3
"""
Franky Shaw Lander Build Script
Replaces placeholders and injects TikTok overlays
"""
import json
import re
from datetime import datetime, timedelta

# Load all JSON data
with open("intelligence-report.json", "r") as f:
    intelligence = json.load(f)

with open("asset-catalog.json", "r") as f:
    assets = json.load(f)

with open("copy-content.json", "r") as f:
    copy = json.load(f)

# Load template
with open(
    "/Users/nelsonchan/.claude/skills/franky-shaw-lander/TEMPLATE-BASE.html", "r"
) as f:
    html = f.read()

# Calculate delivery date (3 days from now)
delivery_date = (datetime.now() + timedelta(days=3)).strftime("%a, %b %d")

# ============================================================
# PLACEHOLDER REPLACEMENTS
# ============================================================
replacements = {
    # Core Product Info
    "{{PRODUCT_NAME}}": intelligence["product_name"],
    "{{BRAND_NAME}}": intelligence["brand_name"],
    "{{BRAND_NAME_PART1}}": intelligence["brand_name"],
    "{{BRAND_NAME_PART2}}": "",
    "{{PRODUCT_SLUG}}": intelligence["product_slug"],
    "{{REVIEW_COUNT}}": str(intelligence["review_count"]),
    "{{DELIVERY_DATE}}": delivery_date,
    # Announcement
    "{{ANNOUNCEMENT_TEXT}}": copy["announcement_bar"],
    # Features
    "{{FEATURE_1}}": copy["features"][0],
    "{{FEATURE_2}}": copy["features"][1],
    "{{FEATURE_3}}": copy["features"][2],
    "{{FEATURE_4}}": copy["features"][3],
    # Comparison
    "{{COMPARISON_HEADLINE}}": copy["comparison"]["headline"],
    "{{COMPARISON_SUBHEADLINE}}": copy["comparison"]["subheadline"],
    # Market Shortcomings
    "{{PROBLEM_HEADLINE}}": copy["market_shortcomings"]["headline"],
    "{{PROBLEM_1}}": copy["market_shortcomings"]["shortcoming_bullets"][0],
    "{{PROBLEM_2}}": copy["market_shortcomings"]["shortcoming_bullets"][1],
    "{{PROBLEM_3}}": copy["market_shortcomings"]["shortcoming_bullets"][2],
    "{{PROBLEM_4}}": copy["market_shortcomings"]["shortcoming_bullets"][3],
    "{{PROBLEM_5}}": copy["market_shortcomings"]["shortcoming_bullets"][4],
    "{{SOLUTION_HEADLINE}}": copy["market_shortcomings"]["solution_headline"],
    "{{SOLUTION_1}}": copy["market_shortcomings"]["our_solution_bullets"][0],
    "{{SOLUTION_2}}": copy["market_shortcomings"]["our_solution_bullets"][1],
    "{{SOLUTION_3}}": copy["market_shortcomings"]["our_solution_bullets"][2],
    "{{SOLUTION_4}}": copy["market_shortcomings"]["our_solution_bullets"][3],
    "{{SOLUTION_5}}": copy["market_shortcomings"]["our_solution_bullets"][4],
    # Lifestyle
    "{{LIFESTYLE_HEADLINE_1}}": copy["lifestyle"]["headline"],
    "{{LIFESTYLE_LEAD_1}}": copy["lifestyle"]["lead"],
    "{{LIFESTYLE_BODY_1}}": copy["lifestyle"]["body"],
    # Story
    "{{STORY_HEADLINE}}": copy["story"]["headline"],
    "{{STORY_PARAGRAPH_1}}": copy["story"]["paragraph_1"],
    "{{STORY_PARAGRAPH_2}}": copy["story"]["paragraph_2"],
    # Banners
    "{{BANNER_HEADLINE_1}}": copy["banners"][0]["headline"],
    "{{BANNER_SUBHEADLINE_1}}": copy["banners"][0]["subheadline"],
    "{{BANNER_HEADLINE_2}}": copy["banners"][1]["headline"],
    "{{BANNER_SUBHEADLINE_2}}": copy["banners"][1]["subheadline"],
    # FAQs
    "{{FAQ_QUESTION_1}}": copy["faqs"][0]["question"],
    "{{FAQ_ANSWER_1}}": copy["faqs"][0]["answer"],
    "{{FAQ_QUESTION_2}}": copy["faqs"][1]["question"],
    "{{FAQ_ANSWER_2}}": copy["faqs"][1]["answer"],
    "{{FAQ_QUESTION_3}}": copy["faqs"][2]["question"],
    "{{FAQ_ANSWER_3}}": copy["faqs"][2]["answer"],
    "{{FAQ_QUESTION_4}}": copy["faqs"][3]["question"],
    "{{FAQ_ANSWER_4}}": copy["faqs"][3]["answer"],
    "{{FAQ_QUESTION_5}}": copy["faqs"][4]["question"],
    "{{FAQ_ANSWER_5}}": copy["faqs"][4]["answer"],
    # Guarantee
    "{{GUARANTEE_HEADLINE}}": copy["guarantee"]["headline"],
    "{{GUARANTEE_BODY}}": copy["guarantee"]["body"],
    # Footer
    "{{FOOTER_HEADLINE}}": copy["footer"]["headline"],
    "{{FOOTER_SUBHEADLINE}}": copy["footer"]["subheadline"],
    # Order Bump
    "{{ORDER_BUMP_PRODUCT}}": copy["order_bump"]["product_name"],
    "{{ORDER_BUMP_DESCRIPTION}}": copy["order_bump"]["description"],
    # Reviews
    "{{REVIEW_HEADLINE_1}}": copy["reviews"][0]["headline"],
    "{{REVIEW_TEXT_1}}": copy["reviews"][0]["text"],
    "{{REVIEW_NAME_1}}": copy["reviews"][0]["name"],
    "{{REVIEW_HEADLINE_2}}": copy["reviews"][1]["headline"],
    "{{REVIEW_TEXT_2}}": copy["reviews"][1]["text"],
    "{{REVIEW_NAME_2}}": copy["reviews"][1]["name"],
    "{{REVIEW_HEADLINE_3}}": copy["reviews"][2]["headline"],
    "{{REVIEW_TEXT_3}}": copy["reviews"][2]["text"],
    "{{REVIEW_NAME_3}}": copy["reviews"][2]["name"],
    "{{REVIEW_HEADLINE_4}}": copy["reviews"][3]["headline"],
    "{{REVIEW_TEXT_4}}": copy["reviews"][3]["text"],
    "{{REVIEW_NAME_4}}": copy["reviews"][3]["name"],
    "{{REVIEW_HEADLINE_5}}": copy["reviews"][4]["headline"],
    "{{REVIEW_TEXT_5}}": copy["reviews"][4]["text"],
    "{{REVIEW_NAME_5}}": copy["reviews"][4]["name"],
    "{{REVIEW_HEADLINE_6}}": copy["reviews"][5]["headline"],
    "{{REVIEW_TEXT_6}}": copy["reviews"][5]["text"],
    "{{REVIEW_NAME_6}}": copy["reviews"][5]["name"],
    "{{REVIEW_HEADLINE_7}}": copy["reviews"][6]["headline"],
    "{{REVIEW_TEXT_7}}": copy["reviews"][6]["text"],
    "{{REVIEW_NAME_7}}": copy["reviews"][6]["name"],
    "{{REVIEW_HEADLINE_8}}": copy["reviews"][7]["headline"],
    "{{REVIEW_TEXT_8}}": copy["reviews"][7]["text"],
    "{{REVIEW_NAME_8}}": copy["reviews"][7]["name"],
    "{{REVIEW_HEADLINE_9}}": copy["reviews"][8]["headline"],
    "{{REVIEW_TEXT_9}}": copy["reviews"][8]["text"],
    "{{REVIEW_NAME_9}}": copy["reviews"][8]["name"],
    # Rotating Testimonials
    "{{ROTATING_TESTIMONIAL_1}}": copy["rotating_testimonials"][0],
    "{{ROTATING_TESTIMONIAL_2}}": copy["rotating_testimonials"][1],
    "{{ROTATING_TESTIMONIAL_3}}": copy["rotating_testimonials"][2],
    "{{ROTATING_TESTIMONIAL_4}}": copy["rotating_testimonials"][3],
    "{{ROTATING_TESTIMONIAL_5}}": copy["rotating_testimonials"][4],
    "{{TESTIMONIAL_NAME_1}}": copy["reviews"][0]["name"],
    "{{TESTIMONIAL_NAME_2}}": copy["reviews"][1]["name"],
    "{{TESTIMONIAL_NAME_3}}": copy["reviews"][2]["name"],
    "{{TESTIMONIAL_NAME_4}}": copy["reviews"][3]["name"],
    "{{TESTIMONIAL_NAME_5}}": copy["reviews"][4]["name"],
    # TikTok Overlays (Hero Q&A)
    "{{QUESTION_USERNAME}}": copy["tiktok_overlays"][0]["question"]["username"],
    "{{QUESTION_AVATAR_INITIAL}}": copy["tiktok_overlays"][0]["question"]["username"][
        0
    ].upper(),
    "{{TIKTOK_QUESTION_1}}": copy["tiktok_overlays"][0]["question"]["text"],
    "{{ANSWER_USERNAME}}": copy["tiktok_overlays"][0]["answer"]["username"],
    "{{ANSWER_AVATAR_INITIAL}}": copy["tiktok_overlays"][0]["answer"]["username"][
        0
    ].upper(),
    "{{TIKTOK_ANSWER_1}}": copy["tiktok_overlays"][0]["answer"]["text"],
    "{{TIKTOK_EMOJI_1}}": "😍",
    # TikTok Pixel (empty)
    "{{TIKTOK_PIXEL_SCRIPT}}": "",
}

# ============================================================
# IMAGE REPLACEMENTS
# ============================================================
image_replacements = {
    # Hero Images
    "{{HERO_IMAGE_1}}": assets["images"]["hero"][0],
    "{{HERO_IMAGE_2}}": assets["images"]["hero"][1],
    "{{HERO_IMAGE_3}}": assets["images"]["hero"][2],
    "{{HERO_IMAGE_4}}": assets["images"]["hero"][3],
    "{{HERO_IMAGE_5}}": assets["images"]["hero"][4],
    "{{HERO_IMAGE_6}}": assets["images"]["hero"][5],
    # Lifestyle Images
    "{{LIFESTYLE_IMAGE_1}}": assets["images"]["lifestyle"][0],
    "{{LIFESTYLE_IMAGE_2}}": assets["images"]["lifestyle"][1],
    "{{LIFESTYLE_IMAGE_3}}": assets["images"]["lifestyle"][2],
    "{{LIFESTYLE_IMAGE_4}}": assets["images"]["lifestyle"][3],
    "{{LIFESTYLE_IMAGE_5}}": assets["images"]["lifestyle"][4],
    "{{LIFESTYLE_IMAGE_6}}": assets["images"]["lifestyle"][5],
    "{{LIFESTYLE_IMAGE_7}}": assets["images"]["lifestyle"][6],
    "{{LIFESTYLE_IMAGE_8}}": assets["images"]["lifestyle"][7],
    # Review Images
    "{{REVIEW_IMAGE_1}}": assets["images"]["reviews"][0],
    "{{REVIEW_IMAGE_2}}": assets["images"]["reviews"][1],
    "{{REVIEW_IMAGE_3}}": assets["images"]["reviews"][2],
    "{{REVIEW_IMAGE_4}}": assets["images"]["reviews"][3],
    "{{REVIEW_IMAGE_5}}": assets["images"]["reviews"][4],
    "{{REVIEW_IMAGE_6}}": assets["images"]["reviews"][5],
    "{{REVIEW_IMAGE_7}}": assets["images"]["reviews"][6],
    "{{REVIEW_IMAGE_8}}": assets["images"]["reviews"][7],
    "{{REVIEW_IMAGE_9}}": assets["images"]["reviews"][8],
    # Comparison
    "{{COMPARISON_OLD_IMAGE}}": assets["images"]["comparison"]["old"],
    "{{COMPARISON_NEW_IMAGE}}": assets["images"]["comparison"]["new"],
    # Banners
    "{{BANNER_IMAGE_1}}": assets["images"]["lifestyle"][0],
    "{{BANNER_IMAGE_2}}": assets["images"]["lifestyle"][1],
    # Order Bump
    "{{ORDER_BUMP_IMAGE}}": assets["images"]["order_bump"],
    # FAQ & Guarantee
    "{{FAQ_IMAGE}}": assets["images"]["lifestyle"][3],
    "{{GUARANTEE_IMAGE}}": assets["images"]["guarantee"],
}

# Apply all replacements
for placeholder, value in {**replacements, **image_replacements}.items():
    html = html.replace(placeholder, value)

# ============================================================
# INJECT BODY TIKTOK OVERLAYS
# ============================================================
print("Injecting TikTok overlays...")

for i, overlay in enumerate(copy["body_overlays"][:8]):  # Max 8 lifestyle images
    image_filename = overlay["assigned_image"]
    position_css = overlay["positioning"]["css"]
    css_string = "; ".join([f"{k}: {v}" for k, v in position_css.items()])

    overlay_html = f"""
        <div class="tiktok-overlay" style="position: absolute; {css_string}; z-index: 10; max-width: 280px;">
          <div class="reply-header" style="background: rgba(0,0,0,0.8); color: white; padding: 4px 8px; font-size: 12px; border-radius: 4px 4px 0 0;">
            Reply to @{overlay['question']['username']}'s comment
          </div>
          <div class="overlay-question" style="background: rgba(0,0,0,0.7); color: white; padding: 8px 12px; font-size: 14px;">
            {overlay['question']['text']}
          </div>
          <div class="overlay-answer" style="background: #E5FF00; color: black; padding: 8px 12px; font-size: 14px; border-radius: 0 0 4px 4px;">
            <span style="font-weight: bold;">@{overlay['answer']['username']}</span>: {overlay['answer']['text']}
          </div>
        </div>
    """

    # Find and replace the lifestyle image wrapper with overlay
    pattern = rf'<div class="img-text-image-wrapper"[^>]*>\s*<img[^>]*src="\./images/product/{re.escape(image_filename)}"[^>]*/>\s*</div>'
    replacement = rf'<div class="img-text-image-wrapper" style="position: relative">\n        <img\n          src="./images/product/{image_filename}"\n          alt="{intelligence['product_name']} lifestyle"\n          loading="lazy"\n          style="width: 100%; height: auto; display: block"\n        />\n        {overlay_html}\n      </div>'
    html = re.sub(pattern, replacement, html)

# ============================================================
# VALIDATION
# ============================================================
print("\nValidating build...")

# Check for remaining placeholders
remaining = re.findall(r"\{\{[^}]+\}\}", html)
if remaining:
    print(f"⚠️  Warning: {len(remaining)} placeholders remaining: {set(remaining)}")
else:
    print("✅ All placeholders replaced")

# Count overlays
hero_overlay_count = html.count("tiktok-overlay")  # Hero has 2 built-in
body_overlay_count = html.count("Reply to")
total_overlays = hero_overlay_count + body_overlay_count
print(
    f"✅ Total TikTok overlays: {total_overlays} (hero: {hero_overlay_count}, body: {body_overlay_count})"
)

# Check for lime color
has_lime = "#E5FF00" in html or "#e5ff00" in html.lower()
print(f"✅ Lime color present: {has_lime}")

# Check for Poppins font
has_poppins = "Poppins" in html
print(f"✅ Poppins font present: {has_poppins}")

# ============================================================
# SAVE OUTPUT
# ============================================================
with open("index.html", "w") as f:
    f.write(html)

print("\n✅ Build complete! Saved to index.html")
