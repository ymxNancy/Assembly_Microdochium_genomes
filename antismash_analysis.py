#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import subprocess
from multiprocessing.pool import Pool

def parse_strain_name(strain_name_file):
    with open(strain_name_file, 'r') as f:
        name_list = []
        for line in f:
            line = line.strip()
            name_list.append(line)
    return name_list

def generate_no_locus_gff(strain_name):
    original_file = strain_name + '_renamed_EVM.gff3'
    cmd = 'sed "s/;locus_tag[^;]*$//" /home/zhanghao/microdochium/compare_mm_mn/gene_prediction/renamed_EVM_annotation/{0} > /home/zhanghao/microdochium/compare_mm_mn/gene_prediction/renamed_EVM_annotation_nolocus/{1}_nolocus.gff3'.format(original_file, strain_name)
    subprocess.check_call(cmd, shell=True)

def parse_antismash(strain_name):
    fasta_file = strain_name + '_whole_genome_v2_soft.fasta'

    cmd = subprocess.check_call("~/bin/run_antismash repeatmask_analyses/masked_genomes/{0} functional_annotation/antismash_annotation --taxon fungi --cassis --fullhmmer --cb-general --cb-knownclusters --cb-subclusters --asf --pfam2go --smcog-trees --cc-mibig --cpus 10 --genefinding-gff3 /input/gene_prediction/renamed_EVM_annotation_nolocus/{1}_nolocus.gff3".format(fasta_file, strain_name), shell=True)
    check = subprocess.check_call(cmd, shell=True)
    if check == 0:
        print(strain_name + ' run successfully.')
    else:
        print(strain_name + ' run unsuccessfully.')

if __name__ == '__main__':
    name_list_file = 'strain_name.txt'
    getted_name_list = parse_strain_name(name_list_file)

    pool = Pool(2)
    generated_nolocus_gff = pool.map(generate_no_locus_gff, getted_name_list)
    antismash_analysis = pool.map(parse_antismash, getted_name_list)


# work dictionary: /home/zhanghao/graminearum/scripts
# command line: screen -L ./antismash_analysis.py isolates_244.txt

