# AI DDR Report Generator

## Overview
This project converts inspection and thermal reports into a structured Detailed Diagnostic Report (DDR).

## Workflow
1. Extract text from PDF reports
2. Extract images (inspection report)
3. Combine data
4. Generate structured DDR report

## Output
- DDR report saved in `output/ddr_report.txt`

## Limitations
- Thermal image extraction skipped due to large file size
- AI step demonstrated manually (can be automated with API)

## Future Improvements
- Full AI automation
- Better image-to-text mapping
- UI dashboard