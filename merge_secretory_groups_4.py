#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import re

def get_group_category(classified_groups_file, group_category_file):
    with open(classified_groups_file, 'r') as f1, open(group_category_file, 'w') as f2:
        for line in f1:
            line = line.strip()
            if not line.startswith('Homology'):
                line = line.split(',')
                group_num = line[0]
                f2.write(group_num + '\t')
                if '&' in line[1]:
                    category = line[1].split()[0]
                    f2.write(category + '\n')
                else:
                    category = line[1]
                    f2.write(category + '\n')

def get_secretory_name(secretory_gene_name_file):
    with open(secretory_gene_name_file, 'r') as f:
        secretory_name_dir = {}
        for line in f:
            line = line.strip()
            secretory_name_dir[line] = 0
    return secretory_name_dir

def get_secretory_group(pantools_homology_groups_file, secretory_name_dir):
    with open(pantools_homology_groups_file, 'r') as f:
        secretory_group_dir = {}
        for line in f:
            line = line.strip()
            if not line.startswith('#'):
                new_line = re.sub(r'#[0-9]+,', ',', line)
                group_num = new_line.split(': ')[0]
                gene_name_list = new_line.split(': ')[1].split(',')
                for gene in gene_name_list:
                    if gene in secretory_name_dir.keys():
                        if group_num not in secretory_group_dir.keys():
                            secretory_group_dir[group_num] = 0
    return secretory_group_dir


def merge_info(secretory_group_dir, group_category_file, secretory_group_category_file):
    with open(group_category_file, 'r') as f1, open(secretory_group_category_file, 'w') as f2:
        for group_category_line in f1:
            group_category_line = group_category_line.strip()
            group_num = group_category_line.split('\t')[0]
            if group_num in secretory_group_dir.keys():
                f2.write(group_category_line + '\tclassic_secretory_protein\n')
            else:
                f2.write(group_category_line + '\tno\n')


if __name__ == '__main__':
    classified_groups_file = '/home/yangmeixin/asiaticum/secretory_protein_prediction/classified_groups.csv'
    group_category_file = '/home/yangmeixin/asiaticum/secretory_protein_prediction/group_category.csv'

    secretory_gene_name_file = '/home/yangmeixin/asiaticum/secretory_protein_prediction/all_classic_secretory_gene_name.txt'
    pantools_homology_groups_file = '/home/yangmeixin/asiaticum/secretory_protein_prediction/pantools_homology_groups.txt'

    secretory_group_category_file = '/home/yangmeixin/asiaticum/secretory_protein_prediction/secretory_group_category_4.txt'

    getted_group_category = get_group_category(classified_groups_file, group_category_file)

    getted_secretory_name_dir = get_secretory_name(secretory_gene_name_file)
    getted_secretory_group = get_secretory_group(pantools_homology_groups_file, getted_secretory_name_dir)

    getted_merge_file = merge_info(getted_secretory_group, group_category_file, secretory_group_category_file)




