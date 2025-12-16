#!/usr/bin/env python3
# -*- coding: utf-8 -*-


'''
docker run braker3
'''

import subprocess
from multiprocessing import Pool

def get_name_list(name_file):
    with open(name_file, 'r') as f:
        name_list = []
        for line in f:
            line = line.strip()
            name_list.append(line)
        return name_list

def conduct_annotation(strain_name):
    cmd_1 = 'mkdir /home/zhanghao/microdochium/compare_mm_mn/gene_prediction/ab_initio_based/braker_analysis/braker3_tmp/{0}'.format(strain_name)
    subprocess.check_call(cmd_1, shell=True)

    cmd_2 = 'docker run -u root -v /home/zhanghao/microdochium:/work --rm -it braker3_genmark-etp:v2 sh -c "braker.pl --genome=compare_mm_mn/repeatmask_analyses/masked_genomes/{0}_whole_genome_v2_soft.fasta --bam=compare_mm_mn/gene_prediction/rna_based/hisat2_stringtie_tmp/{0}/{0}_F00608.sort.bam --gff3 --threads 40 --workingdir=compare_mm_mn/gene_prediction/ab_initio_based/braker_analysis/braker3_tmp/{0}" && cp /home/zhanghao/microdochium/compare_mm_mn/gene_prediction/ab_initio_based/braker_analysis/braker3_tmp/{0}/braker.gff3 /home/zhanghao/microdochium/compare_mm_mn/gene_prediction/ab_initio_based/braker_analysis/braker3_result/{0}_braker3.gff3'.format(strain_name)

    check = subprocess.check_call(cmd_2, shell=True)
    if check == 0:
        print(strain_name + ' run braker3 successfully')
    else:
        print(strain_name + ' run braker3 failed')


if __name__ == '__main__':
    pool = Pool(2)
    name_file = 'strain_name.txt'

    list_name = get_name_list(name_file)
    pool.map(conduct_annotation, list_name)

