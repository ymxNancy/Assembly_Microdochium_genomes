#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from multiprocessing import Pool
import subprocess


def get_strain_list():
    strain_list = []
    for strain_num in range(100,246+1):
        strain_list.append(strain_num)
    return strain_list

def signal_predict(strain_num):
    cmd_1 = 'signalp6 --fastafile /home/yangmeixin/asiaticum/fa_pangenome_246_ph1_group_55/asiaticum_db/proteins/proteins_{0}.fasta --organism eukarya --output_dir /home/yangmeixin/asiaticum/secretory_protein_prediction/signalp_results/{0} --format txt --mode slow-sequential'.format(strain_num)
    check_1 = subprocess.check_call(cmd_1, shell=True)
    if check_1 == 0:
        print(str(strain_num) + ' run signalp successfully')
    else:
        print(str(strain_num) + ' run signalp failed')


def tmhmm_predict(strain_num):
    cmd_2 = 'tmhmm /home/yangmeixin/asiaticum/secretory_protein_prediction/signalp_results/{0}/processed_entries.fasta -noplot > /home/yangmeixin/asiaticum/secretory_protein_prediction/tmhmm_results/{0}_tmhmm.txt'.format(strain_num)
    check_2 = subprocess.check_call(cmd_2, shell=True)
    if check_2 == 0:
        print(str(strain_num) + ' run tmhmm successfully')
    else:
        print(str(strain_num) + ' run tmhmm failed')

def extract_not_transm_gene(strain_num):
    with open('/home/yangmeixin/asiaticum/secretory_protein_prediction/tmhmm_results/{0}_tmhmm.txt'.format(strain_num), 'r') as f:
        not_transm_gene = []
        all_gene_name_list = []
        for line in f:
            line = line.strip()
            if not line.startswith('#'):
                line = line.split('\t')
                all_gene_name_list.append(line[0])

        for gene_name in all_gene_name_list:
            if all_gene_name_list.count(gene_name) == 1:
                not_transm_gene.append(gene_name)
        return not_transm_gene

def get_signalp_seq_dir(strain_num):
    with open('/home/yangmeixin/asiaticum/secretory_protein_prediction/signalp_results/{0}/processed_entries.fasta'.format(strain_num), 'r') as f:
        signalp_seq_dir = {}
        for line in f:
            line = line.strip()
            if line.startswith('>'):
                gene_name = line[1:]
            else:
                signalp_seq_dir[gene_name] = line
        return signalp_seq_dir

def extract_classic_secretory(strain_num, signalp_seq_dir, not_transm_gene):
    with open('/home/yangmeixin/asiaticum/secretory_protein_prediction/classic_secretory_proteins/{0}_classic_secretory.fasta'.format(strain_num), 'w') as f:
        for gene_name in not_transm_gene:
            f.write('>' + gene_name + '\n' + signalp_seq_dir[gene_name] + '\n')

if __name__ == '__main__':
    pool = Pool(2)
    getted_strain_list = get_strain_list()

    pool.map(signal_predict, getted_strain_list)
    pool.map(tmhmm_predict, getted_strain_list)

    for strain_num in range(100,246+1):
        extracted_not_transm_gene = extract_not_transm_gene(strain_num)
        getted_signalp_seq_dir = get_signalp_seq_dir(strain_num)
        extracted_classic_secretory = extract_classic_secretory(strain_num, getted_signalp_seq_dir, extracted_not_transm_gene)


# 提取有信号肽的氨基酸序列，而后将有信号肽的氨基酸序列作为TMHMM的输入文件，进行是否为跨膜蛋白的判断，若不是跨膜蛋白，则该蛋白为分泌蛋白
# /home/yangmeixin/software/tmhmm-2.0c or decodeanhmm.Linux_x86_64 -h

# command line: ./classical_secretory_protein_prediction.py

