#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from sys import argv
from collections import defaultdict

def load_gene_list(gene_list_file):
    with open(gene_list_file, 'r') as f:
        return set(line.strip() for line in f if line.strip())

def extract_gene_windows(gff_file, genome_window_file, gene_names, output_file, window_size=50000):
    window_gene_count = defaultdict(set)  # {(chrom, start, end): set(gene_ids)}
    
    with open(gff_file, 'r') as gff:
        for line in gff:
            if line.startswith("#"):
                continue
            parts = line.strip().split('\t')
            if len(parts) < 9:
                continue
            chrom, _, feature_type, start, end, _, _, _, attributes = parts
            if feature_type != "gene":
                continue

            # 提取 gene ID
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
                window_gene_count[key].add(gene_id)

    # 写入输出文件，包含 gene count
    with open(genome_window_file, 'r') as f1, open(output_file, 'w') as out:
        for line in f1:
            line = line.strip().split()
            chrom = str(line[0])
            start = int(line[1])
            end = int(line[2])
            if (chrom, start, end) in window_gene_count.keys():
                genes = window_gene_count[(chrom, start, end)]
                gene_count = len(genes)
                out.write(f"{chrom}\t{start}\t{end}\t{gene_count}\n")
            else:
                out.write(f"{chrom}\t{start}\t{end}\t0\n")


#    with open(output_file, 'w') as out:
#        for (chrom, start, end), genes in sorted(window_gene_count.items()):
#            gene_count = len(genes)
#            out.write(f"{chrom}\t{start}\t{end}\t{gene_count}\n")


if __name__ == "__main__":
    if len(argv) < 4:
        print("Usage: python script.py <gff_file> <gene_list_file> <genome_window_file> <output_file>")
        exit(1)

    gff_file = argv[1]
    gene_list_file = argv[2]
    genome_window_file = argv[3]
    output_file = argv[4]

    gene_names = load_gene_list(gene_list_file)
    extract_gene_windows(gff_file, genome_window_file, gene_names, output_file)
    print(f"Done. Output written to {output_file}")
