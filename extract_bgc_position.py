#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from sys import argv

def parse_antismash_file(input_path, output_path, window_size=10000):
    with open(input_path, 'r') as infile, open(output_path, 'w') as outfile:
        chrom = None
        for line in infile:
            line = line.strip()
            if line.startswith("Original ID"):
                # 解析染色体ID
                chrom = line.split("::")[-1].strip()
            elif "region" in line and ".." in line:
                # 解析region区间
                parts = line.split()
                range_str = parts[-1]
                start_str, end_str = range_str.split("..")
                start = int(start_str)
                end = int(end_str)

                # 滑窗处理
                pos = (start // window_size ) * window_size  # 第一个区间末端对齐10000
                while pos < end:
                    next_pos = pos + 10000
                    outfile.write(f"{chrom}\t{pos}\t{next_pos}\n")
                    pos = next_pos

if __name__ == "__main__":
    input_file = argv[1]
    output_file = argv[2]
    parse_antismash_file(input_file, output_file)
    print(f"Done. Output written to {output_file}")
