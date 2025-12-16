#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from sys import argv

def load_gene_list(gene_list_file):
    with open(gene_list_file, 'r') as f:
        return set(line.strip() for line in f if line.strip())

def extract_gene_windows(gff_file, gene_names, output_file, window_size=50000):
    seen_windows = set()  # 用于记录已经写过的窗口

    with open(gff_file, 'r') as gff, open(output_file, 'w') as out:
        for line in gff:
            if line.startswith("#"):
                continue
            parts = line.strip().split('\t')
            if len(parts) < 9:
                continue
            chrom, _, feature_type, start, end, _, _, _, attributes = parts
            if feature_type != "gene":
                continue

            # 提取 ID
            gene_id = None
            for attr in attributes.split(";"):
                if attr.startswith("ID="):
                    gene_id = attr.split("=")[1]
                    break

            if gene_id and gene_id in gene_names:
                start_pos = int(start)
                window_start = (start_pos // window_size) * window_size
                window_end = window_start + window_size
                key = (chrom, window_start, window_end)
                if key not in seen_windows:
                    out.write(f"{chrom}\t{window_start}\t{window_end}\n")
                    seen_windows.add(key)

if __name__ == "__main__":
    if len(argv) < 4:
        print("Usage: python script.py <gff_file> <gene_list_file> <output_file>")
        exit(1)

    gff_file = argv[1]
    gene_list_file = argv[2]
    output_file = argv[3]

    gene_names = load_gene_list(gene_list_file)
    extract_gene_windows(gff_file, gene_names, output_file)
    print(f"Done. Output written to {output_file}")
