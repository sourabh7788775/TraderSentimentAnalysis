import json

try:
    with open('d:/Data_engineer/notebooks/Trader_Sentiment_Analysis.ipynb', 'r', encoding='utf-8') as f:
        nb = json.load(f)

    with open('d:/Data_engineer/extracted_content.md', 'w', encoding='utf-8') as out:
        out.write("# Notebook Content Extraction\n\n")

        for i, cell in enumerate(nb['cells']):
            if cell['cell_type'] == 'markdown':
                out.write(f"## Cell {i} (Markdown)\n")
                out.write(''.join(cell['source']))
                out.write("\n" + "-"*20 + "\n\n")
            elif cell['cell_type'] == 'code':
                source = ''.join(cell['source'])
                comments = [line for line in source.split('\n') if line.strip().startswith('#')]
                if comments:
                    out.write(f"## Cell {i} (Code Comments)\n")
                    out.write('\n'.join(comments))
                    out.write("\n" + "-"*20 + "\n\n")
                if 'outputs' in cell and cell['outputs']:
                    out.write(f"## Cell {i} (Outputs - Text)\n")
                    # Simplified output extraction
                    for output in cell['outputs']:
                        if 'text' in output:
                             out.write(''.join(output['text'])[:500] + "\n")
                        elif 'data' in output and 'text/plain' in output['data']:
                             out.write(''.join(output['data']['text/plain'])[:500] + "\n")
                    out.write("\n" + "-"*20 + "\n\n")

    print("Done")

except Exception as e:
    print(f"Error: {e}")
