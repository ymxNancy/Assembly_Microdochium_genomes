#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import subprocess
from sys import argv
from multiprocessing import Pool

def get_genomes_name(genome_name_file):
    name_list = []
    with open(genome_name_file, 'r') as f:
        for line in f:
            line = line.strip()
            name_list.append(line)
    return name_list

def conduct_repeat_analysis(strain_name):
    cmd = 'mkdir /home/zhanghao/microdochium/compare_mm_mn/repeatmask_analyses/repeatmask_tmp_files/{0} && cp /home/zhanghao/microdochium/compare_mm_mn/{0}_whole_genome_v2.fasta /home/zhanghao/microdochium/compare_mm_mn/repeatmask_analyses/repeatmask_tmp_files/{0}/ && cd /home/zhanghao/microdochium/compare_mm_mn/repeatmask_analyses/repeatmask_tmp_files/{0} && docker run -v $(pwd):/work --workdir /work --rm -it --user $(id -u):$(id -u) dfam/tetools:1.2 BuildDatabase -name {0} -engine ncbi {0}_whole_genome_v2.fasta && docker run -v $(pwd):/work --workdir /work --rm -it --user $(id -u):$(id -u) dfam/tetools:1.2 RepeatModeler -database {0} -pa 100 -LTRStruct && docker run -v $(pwd):/work --workdir /work --rm -it --user $(id -u):$(id -u) dfam/tetools:1.2 RepeatMasker {0}_whole_genome_v2.fasta -pa 100 -e ncbi -lib RM*/consensi.fa.classified -dir result_dir -xsmall -gff -html && cp result_dir/*.masked /home/zhanghao/microdochium/compare_mm_mn/repeatmask_analyses/masked_genomes/{0}_whole_genome_v2_soft.fasta'.format(strain_name)

    check = subprocess.check_call(cmd, shell=True)
    if check == 0:
        print(strain_name + ' run successfully')
    else:
        print(strain_name + ' run unsuccessfully')


def main(strain_name):
    repeat_analysis = conduct_repeat_analysis(strain_name)

if __name__ == '__main__':
    genome_name_file = argv[1]
    getted_genomes_name = get_genomes_name(genome_name_file)
    
    pool = Pool(3)
    pool.map(main, getted_genomes_name)

    # command line: screen -L ./repeatmask_analysis.py strain_name.txt
