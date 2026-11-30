from diff_inspector import compare_page

with open("d:\\DPM\\extract\\missing_prelim.txt", "w", encoding="utf-8") as out:
    for i in range(1, 18):
        res = compare_page(i)
        out.write(f"=== FRAME {i}: {res['html_file']} ({res['frame_name']}) ===\n")
        out.write(f"Total extracted: {res['total_items']}, Found: {len(res['found'])}, Missing: {len(res['missing'])}\n")
        out.write("MISSING ITEMS:\n")
        for m in res['missing']:
            out.write(f'  - "{m}"\n')
        out.write("\n")

print("Wrote d:\\DPM\\extract\\missing_prelim.txt")
