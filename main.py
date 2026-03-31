from utils.text_extractor import extract_text
from utils.image_extractor import extract_images

print("🚀 Starting program...")

try:
    # Step 1: Extract text
    inspection_text = extract_text("input/inspection_report.pdf")
    print("✅ Inspection text extracted")

    thermal_text = extract_text("input/thermal_report.pdf")
    print("✅ Thermal text extracted")

    # Step 2: Extract images
    inspection_images = extract_images("input/inspection_report.pdf")
    print("✅ Inspection images extracted")

    thermal_images = extract_images("input/thermal_report.pdf")
    print("✅ Thermal images extracted")

    # Step 3: Save output
    with open("output/ddr_report.txt", "w", encoding="utf-8") as f:
        f.write("=== INSPECTION REPORT ===\n\n")
        f.write(inspection_text)

        f.write("\n\n=== THERMAL REPORT ===\n\n")
        f.write(thermal_text)

        f.write("\n\n=== EXTRACTED IMAGES ===\n")
        for img in inspection_images + thermal_images:
            f.write(f"{img}\n")

    print("🎉 DDR Report Saved Successfully!")

except Exception as e:
    print("❌ ERROR OCCURRED:")
    print(e)