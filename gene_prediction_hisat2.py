#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import subprocess
from multiprocessing import Pool

def parse_strain_names(name_file):
    name_list = []
    with open(name_file, 'r') as f:
        for line in f:
            line = line.strip()
            name_list.append(line)
    return name_list

def perform_hisat2_stringtie(strain_name):
    cmd_1 = 'mkdir /home/zhanghao/microdochium/compare_mm_mn/gene_prediction/rna_based/hisat2_stringtie_tmp/{0} && cd /home/zhanghao/microdochium/compare_mm_mn/gene_prediction/rna_based/hisat2_stringtie_tmp/{0} && ln -s /home/zhanghao/microdochium/compare_mm_mn/repeatmask_analyses/masked_genomes/{0}_whole_genome_v2_soft.fasta ./ && hisat2-build -p40 {0}_whole_genome_v2_soft.fasta {0}'.format(strain_name)
    subprocess.check_call(cmd_1, shell=True)

    cmd_2 = 'cd /home/zhanghao/microdochium/compare_mm_mn/gene_prediction/rna_based/hisat2_stringtie_tmp/{0} && hisat2 -x {0} --max-intronlen 5000 --dta -p 40 -1 /home/zhanghao/microdochium/nivale/ncbi_nivale/rna_seq/merged_F00608_1_qc.fastq.gz -2 /home/zhanghao/microdochium/nivale/ncbi_nivale/rna_seq/merged_F00608_2_qc.fastq.gz -S {0}_F00608.sam && samtools view -buS -@ 40 {0}_F00608.sam | samtools sort -m 7G -@ 40 -o {0}_F00608.sort.bam'.format(strain_name)
    res = subprocess.check_call(cmd_2, shell=True)
    if res == 0:
        print(strain_name + ' run hisat2 successfully')
    else:
        print(strain_name + ' run hisat2 failed')

    cmd_3 = 'cd /home/zhanghao/microdochium/compare_mm_mn/gene_prediction/rna_based/hisat2_stringtie_tmp/{0} && stringtie {0}_F00608.sort.bam -l {0}_F00608 -o {0}_F00608.gtf -p 40'.format(strain_name)
    res = subprocess.check_call(cmd_3, shell=True)
    if res == 0:
        print(strain_name + ' run stringtie successfully')
    else:
        print(strain_name + ' run stringtie failed')

    cmd_4 = 'rm /home/zhanghao/graminearum/gene_prediction/rna_based/hisat2_stringtie_tmp/{0}/*sam'.format(strain_name)
    subprocess.check_call(cmd_4, shell=True)

if __name__ == "__main__":
    getted_name_list = parse_strain_names('strain_name.txt')
    #getted_name_list = parse_strain_names('stringtie_left_3.txt')
    # Create a multiprocessing Pool
    pool = Pool(2)
    # proces strains_list iterable with pool
    pool.map(perform_hisat2_stringtie, getted_name_list)

