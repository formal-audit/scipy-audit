# `sparse.linalg`

[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)

[`sparse/linalg/__init__.py`](#file-scipy-sparse-linalg-__init__-py) · [`sparse/linalg/_dsolve/SuperLU/SRC/ccolumn_bmod.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ccolumn_bmod-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ccolumn_dfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ccolumn_dfs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ccopy_to_ucol.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ccopy_to_ucol-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/cdiagonal.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-cdiagonal-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/cgscon.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-cgscon-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/cgsequ.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-cgsequ-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/cgsisx.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-cgsisx-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/cgsitrf.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-cgsitrf-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/cgsrfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-cgsrfs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/cgssv.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-cgssv-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/cgssvx.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-cgssvx-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/cgstrf.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-cgstrf-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/cgstrs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-cgstrs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/clacon2.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-clacon2-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/clangs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-clangs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/claqgs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-claqgs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/cldperm.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-cldperm-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-cmemory-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/cmyblas2.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-cmyblas2-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/colamd.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-colamd-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/colamd.h`](#file-scipy-sparse-linalg-_dsolve-superlu-src-colamd-h) · [`sparse/linalg/_dsolve/SuperLU/SRC/cpanel_bmod.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-cpanel_bmod-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/cpanel_dfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-cpanel_dfs-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/cpivotL.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-cpivotl-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/cpivotgrowth.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-cpivotgrowth-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/cpruneL.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-cprunel-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/creadMM.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-creadmm-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/creadhb.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-creadhb-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/creadrb.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-creadrb-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/creadtriple.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-creadtriple-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/csnode_bmod.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-csnode_bmod-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/csnode_dfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-csnode_dfs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/csp_blas2.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-csp_blas2-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/csp_blas3.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-csp_blas3-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/cutil.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-cutil-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/dGetDiagU.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dgetdiagu-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dcolumn_bmod.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dcolumn_bmod-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dcolumn_dfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dcolumn_dfs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dcomplex.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dcomplex-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dcopy_to_ucol.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dcopy_to_ucol-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ddiagonal.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ddiagonal-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/dgscon.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dgscon-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dgsequ.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dgsequ-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dgsisx.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dgsisx-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dgsitrf.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dgsitrf-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dgsrfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dgsrfs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dgssv.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dgssv-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/dgssvx.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dgssvx-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dgstrf.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dgstrf-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dgstrs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dgstrs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dlacon2.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dlacon2-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dlangs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dlangs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dlaqgs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dlaqgs-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/dldperm.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dldperm-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dmach.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dmach-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dmemory-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dmyblas2.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dmyblas2-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dpanel_bmod.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dpanel_bmod-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dpanel_dfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dpanel_dfs-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/dpivotL.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dpivotl-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dpivotgrowth.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dpivotgrowth-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dpruneL.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dprunel-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dreadMM.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dreadmm-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dreadhb.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dreadhb-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dreadrb.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dreadrb-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/dreadtriple.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dreadtriple-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dsnode_bmod.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dsnode_bmod-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dsnode_dfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dsnode_dfs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dsp_blas2.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dsp_blas2-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dsp_blas3.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dsp_blas3-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/dutil.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dutil-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/dzsum1.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-dzsum1-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/get_perm_c.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-get_perm_c-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/heap_relax_snode.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-heap_relax_snode-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/icmax1.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-icmax1-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ilu_ccolumn_dfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_ccolumn_dfs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ilu_ccopy_to_ucol.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_ccopy_to_ucol-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/ilu_cdrop_row.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_cdrop_row-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ilu_cpanel_dfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_cpanel_dfs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ilu_cpivotL.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_cpivotl-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ilu_csnode_dfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_csnode_dfs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ilu_dcolumn_dfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_dcolumn_dfs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ilu_dcopy_to_ucol.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_dcopy_to_ucol-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/ilu_ddrop_row.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_ddrop_row-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ilu_dpanel_dfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_dpanel_dfs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ilu_dpivotL.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_dpivotl-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ilu_dsnode_dfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_dsnode_dfs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ilu_heap_relax_snode.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_heap_relax_snode-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ilu_relax_snode.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_relax_snode-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/ilu_scolumn_dfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_scolumn_dfs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ilu_scopy_to_ucol.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_scopy_to_ucol-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ilu_sdrop_row.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_sdrop_row-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ilu_spanel_dfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_spanel_dfs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ilu_spivotL.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_spivotl-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ilu_ssnode_dfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_ssnode_dfs-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/ilu_zcolumn_dfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_zcolumn_dfs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ilu_zcopy_to_ucol.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_zcopy_to_ucol-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ilu_zdrop_row.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_zdrop_row-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ilu_zpanel_dfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_zpanel_dfs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ilu_zpivotL.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_zpivotl-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ilu_zsnode_dfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_zsnode_dfs-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/input_error.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-input_error-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/izmax1.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-izmax1-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/mark_relax.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-mark_relax-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/memory.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-memory-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/mmd.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-mmd-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/qselect.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-qselect-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/relax_snode.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-relax_snode-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/scolumn_bmod.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-scolumn_bmod-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/scolumn_dfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-scolumn_dfs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/scomplex.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-scomplex-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/scopy_to_ucol.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-scopy_to_ucol-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/scsum1.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-scsum1-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/sdiagonal.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-sdiagonal-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/sgscon.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-sgscon-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/sgsequ.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-sgsequ-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/sgsisx.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-sgsisx-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/sgsitrf.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-sgsitrf-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/sgsrfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-sgsrfs-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/sgssv.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-sgssv-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/sgssvx.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-sgssvx-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/sgstrf.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-sgstrf-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/sgstrs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-sgstrs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/slacon2.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-slacon2-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/slangs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-slangs-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/slaqgs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-slaqgs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/sldperm.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-sldperm-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/slu_Cnames.h`](#file-scipy-sparse-linalg-_dsolve-superlu-src-slu_cnames-h) · [`sparse/linalg/_dsolve/SuperLU/SRC/slu_cdefs.h`](#file-scipy-sparse-linalg-_dsolve-superlu-src-slu_cdefs-h) · [`sparse/linalg/_dsolve/SuperLU/SRC/slu_dcomplex.h`](#file-scipy-sparse-linalg-_dsolve-superlu-src-slu_dcomplex-h) · [`sparse/linalg/_dsolve/SuperLU/SRC/slu_ddefs.h`](#file-scipy-sparse-linalg-_dsolve-superlu-src-slu_ddefs-h)

[`sparse/linalg/_dsolve/SuperLU/SRC/slu_scomplex.h`](#file-scipy-sparse-linalg-_dsolve-superlu-src-slu_scomplex-h) · [`sparse/linalg/_dsolve/SuperLU/SRC/slu_sdefs.h`](#file-scipy-sparse-linalg-_dsolve-superlu-src-slu_sdefs-h) · [`sparse/linalg/_dsolve/SuperLU/SRC/slu_util.h`](#file-scipy-sparse-linalg-_dsolve-superlu-src-slu_util-h) · [`sparse/linalg/_dsolve/SuperLU/SRC/slu_zdefs.h`](#file-scipy-sparse-linalg-_dsolve-superlu-src-slu_zdefs-h) · [`sparse/linalg/_dsolve/SuperLU/SRC/smach.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-smach-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/smemory.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-smemory-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/smyblas2.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-smyblas2-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/sp_coletree.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-sp_coletree-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/sp_ienv.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-sp_ienv-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/sp_preorder.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-sp_preorder-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/spanel_bmod.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-spanel_bmod-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/spanel_dfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-spanel_dfs-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/spivotL.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-spivotl-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/spivotgrowth.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-spivotgrowth-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/spruneL.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-sprunel-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/sreadMM.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-sreadmm-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/sreadhb.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-sreadhb-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/sreadrb.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-sreadrb-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/sreadtriple.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-sreadtriple-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ssnode_bmod.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ssnode_bmod-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ssnode_dfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ssnode_dfs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ssp_blas2.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ssp_blas2-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/ssp_blas3.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-ssp_blas3-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/superlu_config.h.in`](#file-scipy-sparse-linalg-_dsolve-superlu-src-superlu_config-h-in)

[`sparse/linalg/_dsolve/SuperLU/SRC/superlu_enum_consts.h`](#file-scipy-sparse-linalg-_dsolve-superlu-src-superlu_enum_consts-h) · [`sparse/linalg/_dsolve/SuperLU/SRC/superlu_timer.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-superlu_timer-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/supermatrix.h`](#file-scipy-sparse-linalg-_dsolve-superlu-src-supermatrix-h) · [`sparse/linalg/_dsolve/SuperLU/SRC/sutil.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-sutil-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/util.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-util-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zcolumn_bmod.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zcolumn_bmod-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/zcolumn_dfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zcolumn_dfs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zcopy_to_ucol.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zcopy_to_ucol-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zdiagonal.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zdiagonal-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zgscon.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zgscon-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zgsequ.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zgsequ-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zgsisx.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zgsisx-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/zgsitrf.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zgsitrf-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zgsrfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zgsrfs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zgssv.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zgssv-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zgssvx.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zgssvx-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zgstrf.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zgstrf-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zgstrs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zgstrs-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/zlacon2.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zlacon2-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zlangs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zlangs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zlaqgs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zlaqgs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zldperm.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zldperm-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zmemory-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zmyblas2.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zmyblas2-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/zpanel_bmod.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zpanel_bmod-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zpanel_dfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zpanel_dfs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zpivotL.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zpivotl-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zpivotgrowth.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zpivotgrowth-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zpruneL.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zprunel-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zreadMM.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zreadmm-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/zreadhb.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zreadhb-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zreadrb.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zreadrb-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zreadtriple.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zreadtriple-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zsnode_bmod.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zsnode_bmod-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zsnode_dfs.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zsnode_dfs-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zsp_blas2.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zsp_blas2-c)

[`sparse/linalg/_dsolve/SuperLU/SRC/zsp_blas3.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zsp_blas3-c) · [`sparse/linalg/_dsolve/SuperLU/SRC/zutil.c`](#file-scipy-sparse-linalg-_dsolve-superlu-src-zutil-c) · [`sparse/linalg/_dsolve/__init__.py`](#file-scipy-sparse-linalg-_dsolve-__init__-py) · [`sparse/linalg/_dsolve/_add_newdocs.py`](#file-scipy-sparse-linalg-_dsolve-_add_newdocs-py) · [`sparse/linalg/_dsolve/_superlu_utils.c`](#file-scipy-sparse-linalg-_dsolve-_superlu_utils-c) · [`sparse/linalg/_dsolve/_superlumodule.c`](#file-scipy-sparse-linalg-_dsolve-_superlumodule-c)

[`sparse/linalg/_dsolve/_superluobject.c`](#file-scipy-sparse-linalg-_dsolve-_superluobject-c) · [`sparse/linalg/_dsolve/_superluobject.h`](#file-scipy-sparse-linalg-_dsolve-_superluobject-h) · [`sparse/linalg/_dsolve/linsolve.py`](#file-scipy-sparse-linalg-_dsolve-linsolve-py) · [`sparse/linalg/_dsolve/scipy_slu_blas_config.h`](#file-scipy-sparse-linalg-_dsolve-scipy_slu_blas_config-h) · [`sparse/linalg/_dsolve/scipy_slu_config.h`](#file-scipy-sparse-linalg-_dsolve-scipy_slu_config-h) · [`sparse/linalg/_eigen/__init__.py`](#file-scipy-sparse-linalg-_eigen-__init__-py)

[`sparse/linalg/_eigen/_svds.py`](#file-scipy-sparse-linalg-_eigen-_svds-py) · [`sparse/linalg/_eigen/_svds_doc.py`](#file-scipy-sparse-linalg-_eigen-_svds_doc-py) · [`sparse/linalg/_eigen/arpack/__init__.py`](#file-scipy-sparse-linalg-_eigen-arpack-__init__-py) · [`sparse/linalg/_eigen/arpack/_arpackmodule.c`](#file-scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c) · [`sparse/linalg/_eigen/arpack/arnaud/include/arnaud/arnaud.h`](#file-scipy-sparse-linalg-_eigen-arpack-arnaud-include-arnaud-arnaud-h) · [`sparse/linalg/_eigen/arpack/arnaud/include/arnaud/types.h`](#file-scipy-sparse-linalg-_eigen-arpack-arnaud-include-arnaud-types-h)

[`sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double.c`](#file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double-c) · [`sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double.h`](#file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double-h) · [`sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double_complex.c`](#file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double_complex-c) · [`sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double_complex.h`](#file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double_complex-h) · [`sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single.c`](#file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single-c) · [`sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single.h`](#file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single-h)

[`sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single_complex.c`](#file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single_complex-c) · [`sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single_complex.h`](#file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single_complex-h) · [`sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_double.c`](#file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_double-c) · [`sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_double.h`](#file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_double-h) · [`sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_single.c`](#file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_single-c) · [`sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_single.h`](#file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_single-h)

[`sparse/linalg/_eigen/arpack/arnaud/src/blaslapack_declarations.h`](#file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-blaslapack_declarations-h) · [`sparse/linalg/_eigen/arpack/arnaud_blas_config.h`](#file-scipy-sparse-linalg-_eigen-arpack-arnaud_blas_config-h) · [`sparse/linalg/_eigen/arpack/arpack.py`](#file-scipy-sparse-linalg-_eigen-arpack-arpack-py) · [`sparse/linalg/_eigen/lobpcg/__init__.py`](#file-scipy-sparse-linalg-_eigen-lobpcg-__init__-py) · [`sparse/linalg/_eigen/lobpcg/lobpcg.py`](#file-scipy-sparse-linalg-_eigen-lobpcg-lobpcg-py) · [`sparse/linalg/_expm_multiply.py`](#file-scipy-sparse-linalg-_expm_multiply-py)

[`sparse/linalg/_funm_multiply_krylov.py`](#file-scipy-sparse-linalg-_funm_multiply_krylov-py) · [`sparse/linalg/_interface.py`](#file-scipy-sparse-linalg-_interface-py) · [`sparse/linalg/_isolve/__init__.py`](#file-scipy-sparse-linalg-_isolve-__init__-py) · [`sparse/linalg/_isolve/_gcrotmk.py`](#file-scipy-sparse-linalg-_isolve-_gcrotmk-py) · [`sparse/linalg/_isolve/iterative.py`](#file-scipy-sparse-linalg-_isolve-iterative-py) · [`sparse/linalg/_isolve/lgmres.py`](#file-scipy-sparse-linalg-_isolve-lgmres-py)

[`sparse/linalg/_isolve/lsmr.py`](#file-scipy-sparse-linalg-_isolve-lsmr-py) · [`sparse/linalg/_isolve/lsqr.py`](#file-scipy-sparse-linalg-_isolve-lsqr-py) · [`sparse/linalg/_isolve/minres.py`](#file-scipy-sparse-linalg-_isolve-minres-py) · [`sparse/linalg/_isolve/tfqmr.py`](#file-scipy-sparse-linalg-_isolve-tfqmr-py) · [`sparse/linalg/_isolve/utils.py`](#file-scipy-sparse-linalg-_isolve-utils-py) · [`sparse/linalg/_matfuncs.py`](#file-scipy-sparse-linalg-_matfuncs-py)

[`sparse/linalg/_norm.py`](#file-scipy-sparse-linalg-_norm-py) · [`sparse/linalg/_onenormest.py`](#file-scipy-sparse-linalg-_onenormest-py) · [`sparse/linalg/_propack/PROPACK/include/propack/propack.h`](#file-scipy-sparse-linalg-_propack-propack-include-propack-propack-h) · [`sparse/linalg/_propack/PROPACK/include/propack/types.h`](#file-scipy-sparse-linalg-_propack-propack-include-propack-types-h) · [`sparse/linalg/_propack/PROPACK/src/common.c`](#file-scipy-sparse-linalg-_propack-propack-src-common-c) · [`sparse/linalg/_propack/PROPACK/src/gemm_overwrite.c`](#file-scipy-sparse-linalg-_propack-propack-src-gemm_overwrite-c)

[`sparse/linalg/_propack/PROPACK/src/getu0.c`](#file-scipy-sparse-linalg-_propack-propack-src-getu0-c) · [`sparse/linalg/_propack/PROPACK/src/gs.c`](#file-scipy-sparse-linalg-_propack-propack-src-gs-c) · [`sparse/linalg/_propack/PROPACK/src/include/blaslapack_declarations.h`](#file-scipy-sparse-linalg-_propack-propack-src-include-blaslapack_declarations-h) · [`sparse/linalg/_propack/PROPACK/src/include/common.h`](#file-scipy-sparse-linalg-_propack-propack-src-include-common-h) · [`sparse/linalg/_propack/PROPACK/src/include/gemm_overwrite.h`](#file-scipy-sparse-linalg-_propack-propack-src-include-gemm_overwrite-h) · [`sparse/linalg/_propack/PROPACK/src/include/getu0.h`](#file-scipy-sparse-linalg-_propack-propack-src-include-getu0-h)

[`sparse/linalg/_propack/PROPACK/src/include/gs.h`](#file-scipy-sparse-linalg-_propack-propack-src-include-gs-h) · [`sparse/linalg/_propack/PROPACK/src/include/lanbpro.h`](#file-scipy-sparse-linalg-_propack-propack-src-include-lanbpro-h) · [`sparse/linalg/_propack/PROPACK/src/include/ritzvec.h`](#file-scipy-sparse-linalg-_propack-propack-src-include-ritzvec-h) · [`sparse/linalg/_propack/PROPACK/src/lanbpro.c`](#file-scipy-sparse-linalg-_propack-propack-src-lanbpro-c) · [`sparse/linalg/_propack/PROPACK/src/lansvd.c`](#file-scipy-sparse-linalg-_propack-propack-src-lansvd-c) · [`sparse/linalg/_propack/PROPACK/src/lansvd_irl.c`](#file-scipy-sparse-linalg-_propack-propack-src-lansvd_irl-c)

[`sparse/linalg/_propack/PROPACK/src/ritzvec.c`](#file-scipy-sparse-linalg-_propack-propack-src-ritzvec-c) · [`sparse/linalg/_propack/_propackmodule.c`](#file-scipy-sparse-linalg-_propack-_propackmodule-c) · [`sparse/linalg/_special_sparse_arrays.py`](#file-scipy-sparse-linalg-_special_sparse_arrays-py) · [`sparse/linalg/_svdp.py`](#file-scipy-sparse-linalg-_svdp-py) · [`sparse/linalg/dsolve.py`](#file-scipy-sparse-linalg-dsolve-py) · [`sparse/linalg/eigen.py`](#file-scipy-sparse-linalg-eigen-py)

[`sparse/linalg/interface.py`](#file-scipy-sparse-linalg-interface-py) · [`sparse/linalg/isolve.py`](#file-scipy-sparse-linalg-isolve-py) · [`sparse/linalg/matfuncs.py`](#file-scipy-sparse-linalg-matfuncs-py)

<a id="file-scipy-sparse-linalg-__init__-py"></a>

## [`scipy/sparse/linalg/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/__init__.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ccolumn_bmod-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ccolumn_bmod.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ccolumn_bmod.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ccolumn_bmod-c-l51-ccolumn-bmod"></a>[`ccolumn_bmod`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ccolumn_bmod.c#L51) · `c` · L51

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ccolumn_dfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ccolumn_dfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ccolumn_dfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ccolumn_dfs-c-l75-ccolumn-dfs"></a>[`ccolumn_dfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ccolumn_dfs.c#L75) · `c` · L75

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ccopy_to_ucol-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ccopy_to_ucol.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ccopy_to_ucol.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ccopy_to_ucol-c-l35-ccopy-to-ucol"></a>[`ccopy_to_ucol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ccopy_to_ucol.c#L35) · `c` · L35

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-cdiagonal-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/cdiagonal.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cdiagonal.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cdiagonal-c-l24-cfill-diag"></a>[`cfill_diag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cdiagonal.c#L24) · `c` · L24
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cdiagonal-c-l75-cdominate"></a>[`cdominate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cdiagonal.c#L75) · `c` · L75

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-cgscon-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgscon.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgscon.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cgscon-c-l84-cgscon"></a>[`cgscon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgscon.c#L84) · `c` · L84

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-cgsequ-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgsequ.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgsequ.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cgsequ-c-l93-cgsequ"></a>[`cgsequ`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgsequ.c#L93) · `c` · L93

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-cgsisx-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgsisx.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgsisx.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cgsisx-c-l403-cgsisx"></a>[`cgsisx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgsisx.c#L403) · `c` · L403

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-cgsitrf-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgsitrf.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgsitrf.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cgsitrf-c-l187-cgsitrf"></a>[`cgsitrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgsitrf.c#L187) · `c` · L187

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-cgsrfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgsrfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgsrfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cgsrfs-c-l140-cgsrfs"></a>[`cgsrfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgsrfs.c#L140) · `c` · L140

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-cgssv-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgssv.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgssv.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cgssv-c-l143-cgssv"></a>[`cgssv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgssv.c#L143) · `c` · L143

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-cgssvx-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgssvx.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgssvx.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cgssvx-c-l357-cgssvx"></a>[`cgssvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgssvx.c#L357) · `c` · L357

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-cgstrf-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgstrf.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgstrf.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cgstrf-c-l200-cgstrf"></a>[`cgstrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgstrf.c#L200) · `c` · L200

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-cgstrs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgstrs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgstrs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cgstrs-c-l92-cgstrs"></a>[`cgstrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgstrs.c#L92) · `c` · L92
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cgstrs-c-l346-cprint-soln"></a>[`cprint_soln`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cgstrs.c#L346) · `c` · L346

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-clacon2-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/clacon2.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/clacon2.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-clacon2-c-l89-clacon2"></a>[`clacon2_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/clacon2.c#L89) · `c` · L89

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-clangs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/clangs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/clangs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-clangs-c-l71-clangs"></a>[`clangs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/clangs.c#L71) · `c` · L71

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-claqgs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/claqgs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/claqgs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-claqgs-c-l91-claqgs"></a>[`claqgs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/claqgs.c#L91) · `c` · L91

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-cldperm-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/cldperm.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cldperm.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cldperm-c-l96-cldperm"></a>[`cldperm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cldperm.c#L96) · `c` · L96

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-cmemory-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmemory-c-l40-stackfull"></a>[`StackFull`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c#L40) · `macro` · L40
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmemory-c-l41-notdoublealign"></a>[`NotDoubleAlign`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c#L41) · `macro` · L41
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmemory-c-l42-doublealign"></a>[`DoubleAlign`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c#L42) · `macro` · L42
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmemory-c-l43-tempspace"></a>[`TempSpace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c#L43) · `macro` · L43
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmemory-c-l45-reduce"></a>[`Reduce`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c#L45) · `macro` · L45
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmemory-c-l55-csetupspace"></a>[`cSetupSpace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c#L55) · `c` · L55
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmemory-c-l71-cuser-malloc"></a>[`cuser_malloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c#L71) · `c` · L71
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmemory-c-l90-cuser-free"></a>[`cuser_free`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c#L90) · `c` · L90
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmemory-c-l111-cqueryspace"></a>[`cQuerySpace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c#L111) · `c` · L111
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmemory-c-l149-ilu-cqueryspace"></a>[`ilu_cQuerySpace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c#L149) · `c` · L149
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmemory-c-l189-clumeminit"></a>[`cLUMemInit`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c#L189) · `c` · L189
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmemory-c-l340-cluworkinit"></a>[`cLUWorkInit`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c#L340) · `c` · L340
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmemory-c-l391-csetrwork"></a>[`cSetRWork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c#L391) · `c` · L391
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmemory-c-l407-cluworkfree"></a>[`cLUWorkFree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c#L407) · `c` · L407
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmemory-c-l429-clumemxpand"></a>[`cLUMemXpand`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c#L429) · `c` · L429
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmemory-c-l482-copy-mem-singlecomplex"></a>[`copy_mem_singlecomplex`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c#L482) · `c` · L482
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmemory-c-l493-cexpand"></a>[`cexpand`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c#L493) · `c` · L493
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmemory-c-l624-cstackcompress"></a>[`cStackCompress`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c#L624) · `c` · L624
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmemory-c-l680-callocatea"></a>[`callocateA`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c#L680) · `c` · L680
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmemory-c-l689-singlecomplexmalloc"></a>[`singlecomplexMalloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c#L689) · `c` · L689
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmemory-c-l699-singlecomplexcalloc"></a>[`singlecomplexCalloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c#L699) · `c` · L699
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmemory-c-l713-cmemory-usage"></a>[`cmemory_usage`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmemory.c#L713) · `c` · L713

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-cmyblas2-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmyblas2.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmyblas2.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmyblas2-c-l39-clsolve"></a>[`clsolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmyblas2.c#L39) · `c` · L39
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmyblas2-c-l116-cusolve"></a>[`cusolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmyblas2.c#L116) · `c` · L116
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cmyblas2-c-l143-cmatvec"></a>[`cmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cmyblas2.c#L143) · `c` · L143

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-colamd-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l767-dense-degree"></a>[`DENSE_DEGREE`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L767) · `macro` · L767
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l770-max"></a>[`MAX`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L770) · `macro` · L770
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l771-min"></a>[`MIN`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L771) · `macro` · L771
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l773-ones-complement"></a>[`ONES_COMPLEMENT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L773) · `macro` · L773
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l800-row-is-dead"></a>[`ROW_IS_DEAD`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L800) · `macro` · L800
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l801-row-is-marked-dead"></a>[`ROW_IS_MARKED_DEAD`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L801) · `macro` · L801
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l802-row-is-alive"></a>[`ROW_IS_ALIVE`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L802) · `macro` · L802
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l803-col-is-dead"></a>[`COL_IS_DEAD`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L803) · `macro` · L803
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l804-col-is-alive"></a>[`COL_IS_ALIVE`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L804) · `macro` · L804
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l805-col-is-dead-principal"></a>[`COL_IS_DEAD_PRINCIPAL`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L805) · `macro` · L805
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l806-kill-row"></a>[`KILL_ROW`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L806) · `macro` · L806
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l807-kill-principal-col"></a>[`KILL_PRINCIPAL_COL`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L807) · `macro` · L807
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l808-kill-non-principal-col"></a>[`KILL_NON_PRINCIPAL_COL`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L808) · `macro` · L808
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l816-index"></a>[`INDEX`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L816) · `macro` · L816
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l819-index"></a>[`INDEX`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L819) · `macro` · L819
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l925-debug0"></a>[`DEBUG0`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L925) · `macro` · L925
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l926-debug1"></a>[`DEBUG1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L926) · `macro` · L926
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l927-debug2"></a>[`DEBUG2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L927) · `macro` · L927
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l928-debug3"></a>[`DEBUG3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L928) · `macro` · L928
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l929-debug4"></a>[`DEBUG4`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L929) · `macro` · L929
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l932-assert"></a>[`ASSERT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L932) · `macro` · L932
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l934-assert"></a>[`ASSERT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L934) · `macro` · L934
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l985-debug0"></a>[`DEBUG0`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L985) · `macro` · L985
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l986-debug1"></a>[`DEBUG1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L986) · `macro` · L986
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l987-debug2"></a>[`DEBUG2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L987) · `macro` · L987
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l988-debug3"></a>[`DEBUG3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L988) · `macro` · L988
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l989-debug4"></a>[`DEBUG4`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L989) · `macro` · L989
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l991-assert"></a>[`ASSERT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L991) · `macro` · L991
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l1021-t-add"></a>[`t_add`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L1021) · `c` · L1021
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l1028-t-mult"></a>[`t_mult`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L1028) · `c` · L1028
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l1039-colamd-c"></a>[`COLAMD_C`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L1039) · `macro` · L1039
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l1042-colamd-r"></a>[`COLAMD_R`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L1042) · `macro` · L1042
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l1046-colamd-recommended"></a>[`colamd_recommended`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L1046) · `compiled` · L1046
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l1046-colamd-recommended-2"></a>[`COLAMD_recommended`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L1046) · `c` · L1046
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l1100-colamd-set-defaults"></a>[`colamd_set_defaults`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L1100) · `compiled` · L1100
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l1100-colamd-set-defaults-2"></a>[`COLAMD_set_defaults`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L1100) · `c` · L1100
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l1129-symamd"></a>[`symamd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L1129) · `compiled` · L1129
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l1129-symamd-main"></a>[`SYMAMD_MAIN`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L1129) · `c` · L1129
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l1449-colamd"></a>[`colamd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L1449) · `compiled` · L1449
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l1449-colamd-main"></a>[`COLAMD_MAIN`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L1449) · `c` · L1449
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l1618-colamd-report"></a>[`colamd_report`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L1618) · `compiled` · L1618
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l1618-colamd-report-2"></a>[`COLAMD_report`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L1618) · `c` · L1618
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l1631-symamd-report"></a>[`symamd_report`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L1631) · `compiled` · L1631
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l1631-symamd-report-2"></a>[`SYMAMD_report`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L1631) · `c` · L1631
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l1661-init-rows-cols"></a>[`init_rows_cols`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L1661) · `c` · L1661
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l1898-init-scoring"></a>[`init_scoring`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L1898) · `c` · L1898
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l2173-find-ordering"></a>[`find_ordering`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L2173) · `c` · L2173
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l2742-order-children"></a>[`order_children`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L2742) · `c` · L2742
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l2843-detect-super-cols"></a>[`detect_super_cols`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L2843) · `compiled` · L2843
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l3000-garbage-collection"></a>[`garbage_collection`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L3000) · `c` · L3000
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l3132-clear-mark"></a>[`clear_mark`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L3132) · `c` · L3132
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l3167-print-report"></a>[`print_report`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L3167) · `c` · L3167
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l3325-debug-structures"></a>[`debug_structures`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L3325) · `c` · L3325
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l3412-debug-deg-lists"></a>[`debug_deg_lists`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L3412) · `c` · L3412
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l3486-debug-mark"></a>[`debug_mark`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L3486) · `c` · L3486
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l3522-debug-matrix"></a>[`debug_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L3522) · `c` · L3522
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-c-l3587-colamd-get-debug"></a>[`colamd_get_debug`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.c#L3587) · `c` · L3587

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-colamd-h"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.h)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-colamd-h-l101-colamd-version-code"></a>[`COLAMD_VERSION_CODE`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/colamd.h#L101) · `macro` · L101

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-cpanel_bmod-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/cpanel_bmod.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cpanel_bmod.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cpanel_bmod-c-l60-cpanel-bmod"></a>[`cpanel_bmod`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cpanel_bmod.c#L60) · `c` · L60

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-cpanel_dfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/cpanel_dfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cpanel_dfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cpanel_dfs-c-l68-cpanel-dfs"></a>[`cpanel_dfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cpanel_dfs.c#L68) · `c` · L68

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-cpivotl-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/cpivotL.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cpivotL.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cpivotl-c-l66-cpivotl"></a>[`cpivotL`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cpivotL.c#L66) · `c` · L66

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-cpivotgrowth-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/cpivotgrowth.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cpivotgrowth.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cpivotgrowth-c-l58-cpivotgrowth"></a>[`cPivotGrowth`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cpivotgrowth.c#L58) · `c` · L58

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-cprunel-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/cpruneL.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cpruneL.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cprunel-c-l47-cprunel"></a>[`cpruneL`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cpruneL.c#L47) · `c` · L47

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-creadmm-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadMM.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadMM.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-creadmm-c-l35-creadmm"></a>[`creadMM`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadMM.c#L35) · `c` · L35
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-creadmm-c-l226-creadrhs"></a>[`creadrhs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadMM.c#L226) · `c` · L226

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-creadhb-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadhb.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadhb.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-creadhb-c-l93-cdumpline"></a>[`cDumpLine`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadhb.c#L93) · `c` · L93
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-creadhb-c-l100-cparseintformat"></a>[`cParseIntFormat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadhb.c#L100) · `c` · L100
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-creadhb-c-l113-cparsefloatformat"></a>[`cParseFloatFormat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadhb.c#L113) · `c` · L113
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-creadhb-c-l140-readvector"></a>[`ReadVector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadhb.c#L140) · `c` · L140
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-creadhb-c-l161-creadvalues"></a>[`cReadValues`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadhb.c#L161) · `c` · L161
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-creadhb-c-l200-formfulla"></a>[`FormFullA`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadhb.c#L200) · `c` · L200
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-creadhb-c-l292-creadhb"></a>[`creadhb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadhb.c#L292) · `c` · L292

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-creadrb-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadrb.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadrb.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-creadrb-c-l89-cdumpline"></a>[`cDumpLine`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadrb.c#L89) · `c` · L89
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-creadrb-c-l96-cparseintformat"></a>[`cParseIntFormat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadrb.c#L96) · `c` · L96
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-creadrb-c-l109-cparsefloatformat"></a>[`cParseFloatFormat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadrb.c#L109) · `c` · L109
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-creadrb-c-l136-readvector"></a>[`ReadVector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadrb.c#L136) · `c` · L136
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-creadrb-c-l157-creadvalues"></a>[`cReadValues`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadrb.c#L157) · `c` · L157
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-creadrb-c-l197-formfulla"></a>[`FormFullA`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadrb.c#L197) · `c` · L197
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-creadrb-c-l289-creadrb"></a>[`creadrb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadrb.c#L289) · `c` · L289

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-creadtriple-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadtriple.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadtriple.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-creadtriple-c-l24-creadtriple"></a>[`creadtriple`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadtriple.c#L24) · `c` · L24
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-creadtriple-c-l140-creadrhs"></a>[`creadrhs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/creadtriple.c#L140) · `c` · L140

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-csnode_bmod-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/csnode_bmod.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/csnode_bmod.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-csnode_bmod-c-l40-csnode-bmod"></a>[`csnode_bmod`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/csnode_bmod.c#L40) · `c` · L40

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-csnode_dfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/csnode_dfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/csnode_dfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-csnode_dfs-c-l54-csnode-dfs"></a>[`csnode_dfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/csnode_dfs.c#L54) · `c` · L54

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-csp_blas2-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/csp_blas2.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/csp_blas2.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-csp_blas2-c-l85-sp-ctrsv"></a>[`sp_ctrsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/csp_blas2.c#L85) · `c` · L85
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-csp_blas2-c-l463-sp-cgemv"></a>[`sp_cgemv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/csp_blas2.c#L463) · `c` · L463

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-csp_blas3-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/csp_blas3.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/csp_blas3.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-csp_blas3-c-l125-sp-cgemm"></a>[`sp_cgemm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/csp_blas3.c#L125) · `c` · L125

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-cutil-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/cutil.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cutil.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cutil-c-l38-ccreate-compcol-matrix"></a>[`cCreate_CompCol_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cutil.c#L38) · `c` · L38
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cutil-c-l59-ccreate-comprow-matrix"></a>[`cCreate_CompRow_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cutil.c#L59) · `c` · L59
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cutil-c-l81-ccopy-compcol-matrix"></a>[`cCopy_CompCol_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cutil.c#L81) · `c` · L81
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cutil-c-l102-ccreate-dense-matrix"></a>[`cCreate_Dense_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cutil.c#L102) · `c` · L102
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cutil-c-l120-ccopy-dense-matrix"></a>[`cCopy_Dense_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cutil.c#L120) · `c` · L120
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cutil-c-l133-ccreate-supernode-matrix"></a>[`cCreate_SuperNode_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cutil.c#L133) · `c` · L133
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cutil-c-l163-ccomprow-to-compcol"></a>[`cCompRow_to_CompCol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cutil.c#L163) · `c` · L163
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cutil-c-l201-cprint-compcol-matrix"></a>[`cPrint_CompCol_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cutil.c#L201) · `c` · L201
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cutil-c-l225-cprint-supernode-matrix"></a>[`cPrint_SuperNode_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cutil.c#L225) · `c` · L225
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cutil-c-l276-cprint-dense-matrix"></a>[`cPrint_Dense_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cutil.c#L276) · `c` · L276
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cutil-c-l298-cprint-lu-col"></a>[`cprint_lu_col`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cutil.c#L298) · `c` · L298
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cutil-c-l340-ccheck-tempv"></a>[`ccheck_tempv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cutil.c#L340) · `c` · L340
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cutil-c-l354-cgenxtrue"></a>[`cGenXtrue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cutil.c#L354) · `c` · L354
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cutil-c-l367-cfillrhs"></a>[`cFillRHS`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cutil.c#L367) · `c` · L367
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cutil-c-l394-cfill"></a>[`cfill`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cutil.c#L394) · `c` · L394
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cutil-c-l405-cinf-norm-error"></a>[`cinf_norm_error`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cutil.c#L405) · `c` · L405
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cutil-c-l432-cprintperf"></a>[`cPrintPerf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cutil.c#L432) · `c` · L432
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-cutil-c-l476-print-singlecomplex-vec"></a>[`print_singlecomplex_vec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/cutil.c#L476) · `c` · L476

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dgetdiagu-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dGetDiagU.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dGetDiagU.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dgetdiagu-c-l34-dgetdiagu"></a>[`dGetDiagU`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dGetDiagU.c#L34) · `c` · L34

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dcolumn_bmod-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dcolumn_bmod.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dcolumn_bmod.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dcolumn_bmod-c-l51-dcolumn-bmod"></a>[`dcolumn_bmod`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dcolumn_bmod.c#L51) · `c` · L51

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dcolumn_dfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dcolumn_dfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dcolumn_dfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dcolumn_dfs-c-l75-dcolumn-dfs"></a>[`dcolumn_dfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dcolumn_dfs.c#L75) · `c` · L75

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dcomplex-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dcomplex.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dcomplex.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dcomplex-c-l32-z-div"></a>[`z_div`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dcomplex.c#L32) · `c` · L32
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dcomplex-c-l62-z-abs"></a>[`z_abs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dcomplex.c#L62) · `c` · L62
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dcomplex-c-l84-z-abs1"></a>[`z_abs1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dcomplex.c#L84) · `c` · L84
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dcomplex-c-l96-z-exp"></a>[`z_exp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dcomplex.c#L96) · `c` · L96
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dcomplex-c-l106-d-cnjg"></a>[`d_cnjg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dcomplex.c#L106) · `c` · L106
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dcomplex-c-l113-d-imag"></a>[`d_imag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dcomplex.c#L113) · `c` · L113
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dcomplex-c-l120-z-sgn"></a>[`z_sgn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dcomplex.c#L120) · `c` · L120
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dcomplex-c-l135-z-sqrt"></a>[`z_sqrt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dcomplex.c#L135) · `c` · L135

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dcopy_to_ucol-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dcopy_to_ucol.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dcopy_to_ucol.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dcopy_to_ucol-c-l35-dcopy-to-ucol"></a>[`dcopy_to_ucol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dcopy_to_ucol.c#L35) · `c` · L35

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ddiagonal-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ddiagonal.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ddiagonal.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ddiagonal-c-l24-dfill-diag"></a>[`dfill_diag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ddiagonal.c#L24) · `c` · L24
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ddiagonal-c-l75-ddominate"></a>[`ddominate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ddiagonal.c#L75) · `c` · L75

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dgscon-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgscon.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgscon.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dgscon-c-l84-dgscon"></a>[`dgscon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgscon.c#L84) · `c` · L84

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dgsequ-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgsequ.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgsequ.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dgsequ-c-l93-dgsequ"></a>[`dgsequ`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgsequ.c#L93) · `c` · L93

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dgsisx-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgsisx.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgsisx.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dgsisx-c-l403-dgsisx"></a>[`dgsisx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgsisx.c#L403) · `c` · L403

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dgsitrf-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgsitrf.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgsitrf.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dgsitrf-c-l187-dgsitrf"></a>[`dgsitrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgsitrf.c#L187) · `c` · L187

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dgsrfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgsrfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgsrfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dgsrfs-c-l140-dgsrfs"></a>[`dgsrfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgsrfs.c#L140) · `c` · L140

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dgssv-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgssv.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgssv.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dgssv-c-l143-dgssv"></a>[`dgssv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgssv.c#L143) · `c` · L143

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dgssvx-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgssvx.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgssvx.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dgssvx-c-l357-dgssvx"></a>[`dgssvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgssvx.c#L357) · `c` · L357

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dgstrf-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgstrf.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgstrf.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dgstrf-c-l200-dgstrf"></a>[`dgstrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgstrf.c#L200) · `c` · L200

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dgstrs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgstrs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgstrs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dgstrs-c-l92-dgstrs"></a>[`dgstrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgstrs.c#L92) · `c` · L92
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dgstrs-c-l333-dprint-soln"></a>[`dprint_soln`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dgstrs.c#L333) · `c` · L333

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dlacon2-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dlacon2.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dlacon2.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dlacon2-c-l88-dlacon2"></a>[`dlacon2_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dlacon2.c#L88) · `c` · L88
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dlacon2-c-l110-d-sign"></a>[`d_sign`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dlacon2.c#L110) · `macro` · L110
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dlacon2-c-l111-i-dnnt"></a>[`i_dnnt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dlacon2.c#L111) · `macro` · L111

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dlangs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dlangs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dlangs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dlangs-c-l71-dlangs"></a>[`dlangs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dlangs.c#L71) · `c` · L71

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dlaqgs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dlaqgs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dlaqgs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dlaqgs-c-l91-dlaqgs"></a>[`dlaqgs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dlaqgs.c#L91) · `c` · L91

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dldperm-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dldperm.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dldperm.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dldperm-c-l96-dldperm"></a>[`dldperm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dldperm.c#L96) · `c` · L96

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dmach-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmach.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmach.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmach-c-l18-dmach"></a>[`dmach`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmach.c#L18) · `c` · L18

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dmemory-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmemory-c-l40-stackfull"></a>[`StackFull`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c#L40) · `macro` · L40
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmemory-c-l41-notdoublealign"></a>[`NotDoubleAlign`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c#L41) · `macro` · L41
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmemory-c-l42-doublealign"></a>[`DoubleAlign`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c#L42) · `macro` · L42
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmemory-c-l43-tempspace"></a>[`TempSpace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c#L43) · `macro` · L43
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmemory-c-l45-reduce"></a>[`Reduce`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c#L45) · `macro` · L45
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmemory-c-l55-dsetupspace"></a>[`dSetupSpace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c#L55) · `c` · L55
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmemory-c-l71-duser-malloc"></a>[`duser_malloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c#L71) · `c` · L71
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmemory-c-l90-duser-free"></a>[`duser_free`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c#L90) · `c` · L90
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmemory-c-l111-dqueryspace"></a>[`dQuerySpace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c#L111) · `c` · L111
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmemory-c-l149-ilu-dqueryspace"></a>[`ilu_dQuerySpace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c#L149) · `c` · L149
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmemory-c-l189-dlumeminit"></a>[`dLUMemInit`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c#L189) · `c` · L189
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmemory-c-l340-dluworkinit"></a>[`dLUWorkInit`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c#L340) · `c` · L340
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmemory-c-l391-dsetrwork"></a>[`dSetRWork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c#L391) · `c` · L391
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmemory-c-l407-dluworkfree"></a>[`dLUWorkFree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c#L407) · `c` · L407
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmemory-c-l429-dlumemxpand"></a>[`dLUMemXpand`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c#L429) · `c` · L429
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmemory-c-l482-copy-mem-double"></a>[`copy_mem_double`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c#L482) · `c` · L482
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmemory-c-l493-dexpand"></a>[`dexpand`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c#L493) · `c` · L493
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmemory-c-l624-dstackcompress"></a>[`dStackCompress`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c#L624) · `c` · L624
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmemory-c-l680-dallocatea"></a>[`dallocateA`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c#L680) · `c` · L680
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmemory-c-l689-doublemalloc"></a>[`doubleMalloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c#L689) · `c` · L689
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmemory-c-l699-doublecalloc"></a>[`doubleCalloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c#L699) · `c` · L699
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmemory-c-l713-dmemory-usage"></a>[`dmemory_usage`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmemory.c#L713) · `c` · L713

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dmyblas2-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmyblas2.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmyblas2.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmyblas2-c-l38-dlsolve"></a>[`dlsolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmyblas2.c#L38) · `c` · L38
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmyblas2-c-l136-dusolve"></a>[`dusolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmyblas2.c#L136) · `c` · L136
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dmyblas2-c-l161-dmatvec"></a>[`dmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dmyblas2.c#L161) · `c` · L161

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dpanel_bmod-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dpanel_bmod.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dpanel_bmod.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dpanel_bmod-c-l60-dpanel-bmod"></a>[`dpanel_bmod`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dpanel_bmod.c#L60) · `c` · L60

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dpanel_dfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dpanel_dfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dpanel_dfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dpanel_dfs-c-l68-dpanel-dfs"></a>[`dpanel_dfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dpanel_dfs.c#L68) · `c` · L68

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dpivotl-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dpivotL.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dpivotL.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dpivotl-c-l66-dpivotl"></a>[`dpivotL`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dpivotL.c#L66) · `c` · L66

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dpivotgrowth-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dpivotgrowth.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dpivotgrowth.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dpivotgrowth-c-l58-dpivotgrowth"></a>[`dPivotGrowth`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dpivotgrowth.c#L58) · `c` · L58

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dprunel-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dpruneL.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dpruneL.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dprunel-c-l47-dprunel"></a>[`dpruneL`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dpruneL.c#L47) · `c` · L47

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dreadmm-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadMM.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadMM.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dreadmm-c-l35-dreadmm"></a>[`dreadMM`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadMM.c#L35) · `c` · L35
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dreadmm-c-l226-dreadrhs"></a>[`dreadrhs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadMM.c#L226) · `c` · L226

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dreadhb-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadhb.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadhb.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dreadhb-c-l93-ddumpline"></a>[`dDumpLine`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadhb.c#L93) · `c` · L93
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dreadhb-c-l100-dparseintformat"></a>[`dParseIntFormat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadhb.c#L100) · `c` · L100
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dreadhb-c-l113-dparsefloatformat"></a>[`dParseFloatFormat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadhb.c#L113) · `c` · L113
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dreadhb-c-l140-readvector"></a>[`ReadVector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadhb.c#L140) · `c` · L140
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dreadhb-c-l160-dreadvalues"></a>[`dReadValues`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadhb.c#L160) · `c` · L160
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dreadhb-c-l190-formfulla"></a>[`FormFullA`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadhb.c#L190) · `c` · L190
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dreadhb-c-l282-dreadhb"></a>[`dreadhb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadhb.c#L282) · `c` · L282

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dreadrb-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadrb.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadrb.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dreadrb-c-l89-ddumpline"></a>[`dDumpLine`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadrb.c#L89) · `c` · L89
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dreadrb-c-l96-dparseintformat"></a>[`dParseIntFormat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadrb.c#L96) · `c` · L96
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dreadrb-c-l109-dparsefloatformat"></a>[`dParseFloatFormat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadrb.c#L109) · `c` · L109
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dreadrb-c-l136-readvector"></a>[`ReadVector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadrb.c#L136) · `c` · L136
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dreadrb-c-l156-dreadvalues"></a>[`dReadValues`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadrb.c#L156) · `c` · L156
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dreadrb-c-l188-formfulla"></a>[`FormFullA`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadrb.c#L188) · `c` · L188
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dreadrb-c-l280-dreadrb"></a>[`dreadrb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadrb.c#L280) · `c` · L280

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dreadtriple-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadtriple.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadtriple.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dreadtriple-c-l25-dreadtriple"></a>[`dreadtriple`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadtriple.c#L25) · `c` · L25
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dreadtriple-c-l141-dreadrhs"></a>[`dreadrhs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dreadtriple.c#L141) · `c` · L141

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dsnode_bmod-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dsnode_bmod.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dsnode_bmod.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dsnode_bmod-c-l40-dsnode-bmod"></a>[`dsnode_bmod`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dsnode_bmod.c#L40) · `c` · L40

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dsnode_dfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dsnode_dfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dsnode_dfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dsnode_dfs-c-l54-dsnode-dfs"></a>[`dsnode_dfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dsnode_dfs.c#L54) · `c` · L54

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dsp_blas2-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dsp_blas2.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dsp_blas2.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dsp_blas2-c-l85-sp-dtrsv"></a>[`sp_dtrsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dsp_blas2.c#L85) · `c` · L85
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dsp_blas2-c-l375-sp-dgemv"></a>[`sp_dgemv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dsp_blas2.c#L375) · `c` · L375

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dsp_blas3-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dsp_blas3.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dsp_blas3.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dsp_blas3-c-l125-sp-dgemm"></a>[`sp_dgemm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dsp_blas3.c#L125) · `c` · L125

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dutil-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dutil.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dutil.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dutil-c-l38-dcreate-compcol-matrix"></a>[`dCreate_CompCol_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dutil.c#L38) · `c` · L38
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dutil-c-l59-dcreate-comprow-matrix"></a>[`dCreate_CompRow_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dutil.c#L59) · `c` · L59
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dutil-c-l81-dcopy-compcol-matrix"></a>[`dCopy_CompCol_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dutil.c#L81) · `c` · L81
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dutil-c-l102-dcreate-dense-matrix"></a>[`dCreate_Dense_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dutil.c#L102) · `c` · L102
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dutil-c-l120-dcopy-dense-matrix"></a>[`dCopy_Dense_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dutil.c#L120) · `c` · L120
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dutil-c-l133-dcreate-supernode-matrix"></a>[`dCreate_SuperNode_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dutil.c#L133) · `c` · L133
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dutil-c-l163-dcomprow-to-compcol"></a>[`dCompRow_to_CompCol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dutil.c#L163) · `c` · L163
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dutil-c-l201-dprint-compcol-matrix"></a>[`dPrint_CompCol_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dutil.c#L201) · `c` · L201
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dutil-c-l225-dprint-supernode-matrix"></a>[`dPrint_SuperNode_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dutil.c#L225) · `c` · L225
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dutil-c-l275-dprint-dense-matrix"></a>[`dPrint_Dense_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dutil.c#L275) · `c` · L275
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dutil-c-l297-dprint-lu-col"></a>[`dprint_lu_col`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dutil.c#L297) · `c` · L297
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dutil-c-l339-dcheck-tempv"></a>[`dcheck_tempv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dutil.c#L339) · `c` · L339
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dutil-c-l353-dgenxtrue"></a>[`dGenXtrue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dutil.c#L353) · `c` · L353
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dutil-c-l365-dfillrhs"></a>[`dFillRHS`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dutil.c#L365) · `c` · L365
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dutil-c-l392-dfill"></a>[`dfill`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dutil.c#L392) · `c` · L392
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dutil-c-l403-dinf-norm-error"></a>[`dinf_norm_error`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dutil.c#L403) · `c` · L403
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dutil-c-l428-dprintperf"></a>[`dPrintPerf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dutil.c#L428) · `c` · L428
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dutil-c-l472-print-double-vec"></a>[`print_double_vec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dutil.c#L472) · `c` · L472

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-dzsum1-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/dzsum1.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dzsum1.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dzsum1-c-l54-dzsum1-slu"></a>[`dzsum1_slu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dzsum1.c#L54) · `c` · L54
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-dzsum1-c-l65-cx"></a>[`CX`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/dzsum1.c#L65) · `macro` · L65

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-get_perm_c-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/get_perm_c.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/get_perm_c.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-get_perm_c-c-l42-get-colamd"></a>[`get_colamd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/get_perm_c.c#L42) · `c` · L42
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-get_perm_c-c-l80-get-metis"></a>[`get_metis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/get_perm_c.c#L80) · `c` · L80
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-get_perm_c-c-l154-getata"></a>[`getata`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/get_perm_c.c#L154) · `c` · L154
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-get_perm_c-c-l283-at-plus-a"></a>[`at_plus_a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/get_perm_c.c#L283) · `c` · L283
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-get_perm_c-c-l426-get-perm-c"></a>[`get_perm_c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/get_perm_c.c#L426) · `c` · L426

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-heap_relax_snode-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/heap_relax_snode.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/heap_relax_snode.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-heap_relax_snode-c-l46-heap-relax-snode"></a>[`heap_relax_snode`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/heap_relax_snode.c#L46) · `c` · L46

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-icmax1-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/icmax1.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/icmax1.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-icmax1-c-l54-icmax1-slu"></a>[`icmax1_slu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/icmax1.c#L54) · `c` · L54
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-icmax1-c-l70-cx"></a>[`CX`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/icmax1.c#L70) · `macro` · L70

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_ccolumn_dfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_ccolumn_dfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_ccolumn_dfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_ccolumn_dfs-c-l60-ilu-ccolumn-dfs"></a>[`ilu_ccolumn_dfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_ccolumn_dfs.c#L60) · `c` · L60

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_ccopy_to_ucol-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_ccopy_to_ucol.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_ccopy_to_ucol.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_ccopy_to_ucol-c-l33-compare"></a>[`_compare_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_ccopy_to_ucol.c#L33) · `c` · L33
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_ccopy_to_ucol-c-l43-ilu-ccopy-to-ucol"></a>[`ilu_ccopy_to_ucol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_ccopy_to_ucol.c#L43) · `c` · L43

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_cdrop_row-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_cdrop_row.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_cdrop_row.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_cdrop_row-c-l37-compare"></a>[`_compare_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_cdrop_row.c#L37) · `c` · L37
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_cdrop_row-c-l54-ilu-cdrop-row"></a>[`ilu_cdrop_row`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_cdrop_row.c#L54) · `c` · L54

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_cpanel_dfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_cpanel_dfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_cpanel_dfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_cpanel_dfs-c-l55-ilu-cpanel-dfs"></a>[`ilu_cpanel_dfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_cpanel_dfs.c#L55) · `c` · L55

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_cpivotl-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_cpivotL.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_cpivotL.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_cpivotl-c-l29-sgn"></a>[`SGN`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_cpivotL.c#L29) · `macro` · L29
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_cpivotl-c-l56-ilu-cpivotl"></a>[`ilu_cpivotL`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_cpivotL.c#L56) · `c` · L56

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_csnode_dfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_csnode_dfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_csnode_dfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_csnode_dfs-c-l41-ilu-csnode-dfs"></a>[`ilu_csnode_dfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_csnode_dfs.c#L41) · `c` · L41

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_dcolumn_dfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_dcolumn_dfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_dcolumn_dfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_dcolumn_dfs-c-l60-ilu-dcolumn-dfs"></a>[`ilu_dcolumn_dfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_dcolumn_dfs.c#L60) · `c` · L60

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_dcopy_to_ucol-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_dcopy_to_ucol.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_dcopy_to_ucol.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_dcopy_to_ucol-c-l33-compare"></a>[`_compare_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_dcopy_to_ucol.c#L33) · `c` · L33
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_dcopy_to_ucol-c-l43-ilu-dcopy-to-ucol"></a>[`ilu_dcopy_to_ucol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_dcopy_to_ucol.c#L43) · `c` · L43

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_ddrop_row-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_ddrop_row.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_ddrop_row.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_ddrop_row-c-l36-compare"></a>[`_compare_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_ddrop_row.c#L36) · `c` · L36
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_ddrop_row-c-l53-ilu-ddrop-row"></a>[`ilu_ddrop_row`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_ddrop_row.c#L53) · `c` · L53

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_dpanel_dfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_dpanel_dfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_dpanel_dfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_dpanel_dfs-c-l55-ilu-dpanel-dfs"></a>[`ilu_dpanel_dfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_dpanel_dfs.c#L55) · `c` · L55

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_dpivotl-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_dpivotL.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_dpivotL.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_dpivotl-c-l29-sgn"></a>[`SGN`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_dpivotL.c#L29) · `macro` · L29
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_dpivotl-c-l56-ilu-dpivotl"></a>[`ilu_dpivotL`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_dpivotL.c#L56) · `c` · L56

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_dsnode_dfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_dsnode_dfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_dsnode_dfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_dsnode_dfs-c-l41-ilu-dsnode-dfs"></a>[`ilu_dsnode_dfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_dsnode_dfs.c#L41) · `c` · L41

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_heap_relax_snode-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_heap_relax_snode.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_heap_relax_snode.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_heap_relax_snode-c-l34-ilu-heap-relax-snode"></a>[`ilu_heap_relax_snode`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_heap_relax_snode.c#L34) · `c` · L34

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_relax_snode-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_relax_snode.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_relax_snode.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_relax_snode-c-l33-ilu-relax-snode"></a>[`ilu_relax_snode`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_relax_snode.c#L33) · `c` · L33

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_scolumn_dfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_scolumn_dfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_scolumn_dfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_scolumn_dfs-c-l60-ilu-scolumn-dfs"></a>[`ilu_scolumn_dfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_scolumn_dfs.c#L60) · `c` · L60

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_scopy_to_ucol-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_scopy_to_ucol.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_scopy_to_ucol.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_scopy_to_ucol-c-l33-compare"></a>[`_compare_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_scopy_to_ucol.c#L33) · `c` · L33
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_scopy_to_ucol-c-l43-ilu-scopy-to-ucol"></a>[`ilu_scopy_to_ucol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_scopy_to_ucol.c#L43) · `c` · L43

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_sdrop_row-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_sdrop_row.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_sdrop_row.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_sdrop_row-c-l36-compare"></a>[`_compare_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_sdrop_row.c#L36) · `c` · L36
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_sdrop_row-c-l53-ilu-sdrop-row"></a>[`ilu_sdrop_row`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_sdrop_row.c#L53) · `c` · L53

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_spanel_dfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_spanel_dfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_spanel_dfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_spanel_dfs-c-l55-ilu-spanel-dfs"></a>[`ilu_spanel_dfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_spanel_dfs.c#L55) · `c` · L55

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_spivotl-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_spivotL.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_spivotL.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_spivotl-c-l29-sgn"></a>[`SGN`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_spivotL.c#L29) · `macro` · L29
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_spivotl-c-l56-ilu-spivotl"></a>[`ilu_spivotL`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_spivotL.c#L56) · `c` · L56

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_ssnode_dfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_ssnode_dfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_ssnode_dfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_ssnode_dfs-c-l41-ilu-ssnode-dfs"></a>[`ilu_ssnode_dfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_ssnode_dfs.c#L41) · `c` · L41

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_zcolumn_dfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_zcolumn_dfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_zcolumn_dfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_zcolumn_dfs-c-l60-ilu-zcolumn-dfs"></a>[`ilu_zcolumn_dfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_zcolumn_dfs.c#L60) · `c` · L60

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_zcopy_to_ucol-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_zcopy_to_ucol.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_zcopy_to_ucol.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_zcopy_to_ucol-c-l33-compare"></a>[`_compare_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_zcopy_to_ucol.c#L33) · `c` · L33
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_zcopy_to_ucol-c-l43-ilu-zcopy-to-ucol"></a>[`ilu_zcopy_to_ucol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_zcopy_to_ucol.c#L43) · `c` · L43

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_zdrop_row-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_zdrop_row.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_zdrop_row.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_zdrop_row-c-l37-compare"></a>[`_compare_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_zdrop_row.c#L37) · `c` · L37
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_zdrop_row-c-l54-ilu-zdrop-row"></a>[`ilu_zdrop_row`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_zdrop_row.c#L54) · `c` · L54

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_zpanel_dfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_zpanel_dfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_zpanel_dfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_zpanel_dfs-c-l55-ilu-zpanel-dfs"></a>[`ilu_zpanel_dfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_zpanel_dfs.c#L55) · `c` · L55

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_zpivotl-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_zpivotL.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_zpivotL.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_zpivotl-c-l29-sgn"></a>[`SGN`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_zpivotL.c#L29) · `macro` · L29
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_zpivotl-c-l56-ilu-zpivotl"></a>[`ilu_zpivotL`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_zpivotL.c#L56) · `c` · L56

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ilu_zsnode_dfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_zsnode_dfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_zsnode_dfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ilu_zsnode_dfs-c-l41-ilu-zsnode-dfs"></a>[`ilu_zsnode_dfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ilu_zsnode_dfs.c#L41) · `c` · L41

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-input_error-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/input_error.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/input_error.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-input_error-c-l45-input-error"></a>[`input_error`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/input_error.c#L45) · `c` · L45

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-izmax1-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/izmax1.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/izmax1.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-izmax1-c-l55-izmax1-slu"></a>[`izmax1_slu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/izmax1.c#L55) · `c` · L55
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-izmax1-c-l68-cx"></a>[`CX`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/izmax1.c#L68) · `macro` · L68

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-mark_relax-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/mark_relax.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/mark_relax.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-mark_relax-c-l30-mark-relax"></a>[`mark_relax`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/mark_relax.c#L30) · `c` · L30

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-memory-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/memory.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/memory.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-memory-c-l35-superlu-malloc"></a>[`superlu_malloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/memory.c#L35) · `c` · L35
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-memory-c-l55-superlu-free"></a>[`superlu_free`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/memory.c#L55) · `c` · L55
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-memory-c-l88-superlu-malloc"></a>[`superlu_malloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/memory.c#L88) · `c` · L88
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-memory-c-l95-superlu-free"></a>[`superlu_free`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/memory.c#L95) · `c` · L95
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-memory-c-l105-setiwork"></a>[`SetIWork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/memory.c#L105) · `c` · L105
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-memory-c-l127-copy-mem-int"></a>[`copy_mem_int`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/memory.c#L127) · `c` · L127
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-memory-c-l137-user-bcopy"></a>[`user_bcopy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/memory.c#L137) · `c` · L137
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-memory-c-l147-int32malloc"></a>[`int32Malloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/memory.c#L147) · `c` · L147
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-memory-c-l157-intmalloc"></a>[`intMalloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/memory.c#L157) · `c` · L157
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-memory-c-l167-int32calloc"></a>[`int32Calloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/memory.c#L167) · `c` · L167
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-memory-c-l179-intcalloc"></a>[`intCalloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/memory.c#L179) · `c` · L179

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-mmd-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/mmd.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/mmd.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-mmd-c-l67-genmmd"></a>[`genmmd_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/mmd.c#L67) · `c` · L67
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-mmd-c-l259-slu-mmdint"></a>[`slu_mmdint_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/mmd.c#L259) · `c` · L259
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-mmd-c-l340-slu-mmdelm"></a>[`slu_mmdelm_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/mmd.c#L340) · `c` · L340
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-mmd-c-l589-slu-mmdupd"></a>[`slu_mmdupd_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/mmd.c#L589) · `c` · L589
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-mmd-c-l946-slu-mmdnum"></a>[`slu_mmdnum_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/mmd.c#L946) · `c` · L946

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-qselect-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/qselect.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/qselect.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-qselect-c-l24-dqselect"></a>[`dqselect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/qselect.c#L24) · `c` · L24
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-qselect-c-l55-sqselect"></a>[`sqselect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/qselect.c#L55) · `c` · L55

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-relax_snode-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/relax_snode.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/relax_snode.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-relax_snode-c-l44-relax-snode"></a>[`relax_snode`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/relax_snode.c#L44) · `c` · L44

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-scolumn_bmod-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/scolumn_bmod.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/scolumn_bmod.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-scolumn_bmod-c-l51-scolumn-bmod"></a>[`scolumn_bmod`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/scolumn_bmod.c#L51) · `c` · L51

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-scolumn_dfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/scolumn_dfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/scolumn_dfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-scolumn_dfs-c-l75-scolumn-dfs"></a>[`scolumn_dfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/scolumn_dfs.c#L75) · `c` · L75

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-scomplex-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/scomplex.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/scomplex.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-scomplex-c-l32-c-div"></a>[`c_div`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/scomplex.c#L32) · `c` · L32
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-scomplex-c-l62-c-abs"></a>[`c_abs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/scomplex.c#L62) · `c` · L62
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-scomplex-c-l84-c-abs1"></a>[`c_abs1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/scomplex.c#L84) · `c` · L84
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-scomplex-c-l96-c-exp"></a>[`c_exp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/scomplex.c#L96) · `c` · L96
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-scomplex-c-l106-r-cnjg"></a>[`r_cnjg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/scomplex.c#L106) · `c` · L106
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-scomplex-c-l113-r-imag"></a>[`r_imag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/scomplex.c#L113) · `c` · L113
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-scomplex-c-l120-c-sgn"></a>[`c_sgn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/scomplex.c#L120) · `c` · L120
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-scomplex-c-l135-c-sqrt"></a>[`c_sqrt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/scomplex.c#L135) · `c` · L135

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-scopy_to_ucol-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/scopy_to_ucol.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/scopy_to_ucol.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-scopy_to_ucol-c-l35-scopy-to-ucol"></a>[`scopy_to_ucol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/scopy_to_ucol.c#L35) · `c` · L35

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-scsum1-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/scsum1.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/scsum1.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-scsum1-c-l53-scsum1-slu"></a>[`scsum1_slu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/scsum1.c#L53) · `c` · L53
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-scsum1-c-l64-cx"></a>[`CX`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/scsum1.c#L64) · `macro` · L64

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-sdiagonal-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/sdiagonal.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sdiagonal.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sdiagonal-c-l24-sfill-diag"></a>[`sfill_diag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sdiagonal.c#L24) · `c` · L24
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sdiagonal-c-l75-sdominate"></a>[`sdominate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sdiagonal.c#L75) · `c` · L75

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-sgscon-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgscon.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgscon.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sgscon-c-l84-sgscon"></a>[`sgscon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgscon.c#L84) · `c` · L84

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-sgsequ-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgsequ.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgsequ.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sgsequ-c-l93-sgsequ"></a>[`sgsequ`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgsequ.c#L93) · `c` · L93

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-sgsisx-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgsisx.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgsisx.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sgsisx-c-l403-sgsisx"></a>[`sgsisx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgsisx.c#L403) · `c` · L403

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-sgsitrf-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgsitrf.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgsitrf.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sgsitrf-c-l187-sgsitrf"></a>[`sgsitrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgsitrf.c#L187) · `c` · L187

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-sgsrfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgsrfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgsrfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sgsrfs-c-l140-sgsrfs"></a>[`sgsrfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgsrfs.c#L140) · `c` · L140

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-sgssv-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgssv.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgssv.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sgssv-c-l143-sgssv"></a>[`sgssv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgssv.c#L143) · `c` · L143

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-sgssvx-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgssvx.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgssvx.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sgssvx-c-l357-sgssvx"></a>[`sgssvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgssvx.c#L357) · `c` · L357

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-sgstrf-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgstrf.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgstrf.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sgstrf-c-l200-sgstrf"></a>[`sgstrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgstrf.c#L200) · `c` · L200

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-sgstrs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgstrs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgstrs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sgstrs-c-l92-sgstrs"></a>[`sgstrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgstrs.c#L92) · `c` · L92
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sgstrs-c-l333-sprint-soln"></a>[`sprint_soln`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sgstrs.c#L333) · `c` · L333

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-slacon2-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/slacon2.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slacon2.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slacon2-c-l88-slacon2"></a>[`slacon2_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slacon2.c#L88) · `c` · L88
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slacon2-c-l110-d-sign"></a>[`d_sign`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slacon2.c#L110) · `macro` · L110
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slacon2-c-l111-i-dnnt"></a>[`i_dnnt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slacon2.c#L111) · `macro` · L111

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-slangs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/slangs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slangs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slangs-c-l71-slangs"></a>[`slangs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slangs.c#L71) · `c` · L71

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-slaqgs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/slaqgs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slaqgs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slaqgs-c-l91-slaqgs"></a>[`slaqgs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slaqgs.c#L91) · `c` · L91

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-sldperm-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/sldperm.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sldperm.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sldperm-c-l96-sldperm"></a>[`sldperm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sldperm.c#L96) · `c` · L96

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-slu_cnames-h"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_Cnames.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_Cnames.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-slu_cdefs-h"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_cdefs.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_cdefs.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-slu_dcomplex-h"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_dcomplex.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_dcomplex.h)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_dcomplex-h-l37-z-add"></a>[`z_add`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_dcomplex.h#L37) · `macro` · L37
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_dcomplex-h-l41-z-sub"></a>[`z_sub`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_dcomplex.h#L41) · `macro` · L41
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_dcomplex-h-l45-zd-mult"></a>[`zd_mult`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_dcomplex.h#L45) · `macro` · L45
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_dcomplex-h-l49-zz-mult"></a>[`zz_mult`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_dcomplex.h#L49) · `macro` · L49
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_dcomplex-h-l57-zz-conj"></a>[`zz_conj`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_dcomplex.h#L57) · `macro` · L57
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_dcomplex-h-l63-z-eq"></a>[`z_eq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_dcomplex.h#L63) · `macro` · L63

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-slu_ddefs-h"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_ddefs.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_ddefs.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-slu_scomplex-h"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_scomplex.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_scomplex.h)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_scomplex-h-l42-c-add"></a>[`c_add`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_scomplex.h#L42) · `macro` · L42
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_scomplex-h-l46-c-sub"></a>[`c_sub`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_scomplex.h#L46) · `macro` · L46
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_scomplex-h-l50-cs-mult"></a>[`cs_mult`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_scomplex.h#L50) · `macro` · L50
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_scomplex-h-l54-cc-mult"></a>[`cc_mult`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_scomplex.h#L54) · `macro` · L54
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_scomplex-h-l62-cc-conj"></a>[`cc_conj`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_scomplex.h#L62) · `macro` · L62
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_scomplex-h-l68-c-eq"></a>[`c_eq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_scomplex.h#L68) · `macro` · L68

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-slu_sdefs-h"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_sdefs.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_sdefs.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-slu_util-h"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_util.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_util.h)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_util-h-l57-firstcol-of-snode"></a>[`FIRSTCOL_OF_SNODE`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_util.h#L57) · `macro` · L57
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_util-h-l61-num-tempv"></a>[`NUM_TEMPV`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_util.h#L61) · `macro` · L61
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_util-h-l64-user-abort"></a>[`USER_ABORT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_util.h#L64) · `macro` · L64
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_util-h-l67-abort"></a>[`ABORT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_util.h#L67) · `macro` · L67
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_util-h-l75-user-malloc"></a>[`USER_MALLOC`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_util.h#L75) · `macro` · L75
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_util-h-l78-user-malloc"></a>[`USER_MALLOC`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_util.h#L78) · `macro` · L78
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_util-h-l82-superlu-malloc"></a>[`SUPERLU_MALLOC`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_util.h#L82) · `macro` · L82
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_util-h-l85-user-free"></a>[`USER_FREE`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_util.h#L85) · `macro` · L85
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_util-h-l88-superlu-free"></a>[`SUPERLU_FREE`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_util.h#L88) · `macro` · L88
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_util-h-l90-check-malloc"></a>[`CHECK_MALLOC`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_util.h#L90) · `macro` · L90
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_util-h-l96-superlu-max"></a>[`SUPERLU_MAX`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_util.h#L96) · `macro` · L96
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_util-h-l97-superlu-min"></a>[`SUPERLU_MIN`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_util.h#L97) · `macro` · L97
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_util-h-l102-l-sub-start"></a>[`L_SUB_START`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_util.h#L102) · `macro` · L102
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_util-h-l103-l-sub"></a>[`L_SUB`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_util.h#L103) · `macro` · L103
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_util-h-l104-l-nz-start"></a>[`L_NZ_START`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_util.h#L104) · `macro` · L104
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_util-h-l105-l-fst-supc"></a>[`L_FST_SUPC`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_util.h#L105) · `macro` · L105
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_util-h-l106-u-nz-start"></a>[`U_NZ_START`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_util.h#L106) · `macro` · L106
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_util-h-l107-u-sub"></a>[`U_SUB`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_util.h#L107) · `macro` · L107
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-slu_util-h-l125-gluintarray"></a>[`GluIntArray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_util.h#L125) · `macro` · L125

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-slu_zdefs-h"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_zdefs.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/slu_zdefs.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-smach-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/smach.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smach.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smach-c-l18-smach"></a>[`smach`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smach.c#L18) · `c` · L18

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-smemory-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/smemory.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smemory.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smemory-c-l40-stackfull"></a>[`StackFull`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smemory.c#L40) · `macro` · L40
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smemory-c-l41-notdoublealign"></a>[`NotDoubleAlign`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smemory.c#L41) · `macro` · L41
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smemory-c-l42-doublealign"></a>[`DoubleAlign`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smemory.c#L42) · `macro` · L42
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smemory-c-l43-tempspace"></a>[`TempSpace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smemory.c#L43) · `macro` · L43
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smemory-c-l45-reduce"></a>[`Reduce`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smemory.c#L45) · `macro` · L45
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smemory-c-l55-ssetupspace"></a>[`sSetupSpace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smemory.c#L55) · `c` · L55
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smemory-c-l71-suser-malloc"></a>[`suser_malloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smemory.c#L71) · `c` · L71
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smemory-c-l90-suser-free"></a>[`suser_free`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smemory.c#L90) · `c` · L90
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smemory-c-l111-squeryspace"></a>[`sQuerySpace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smemory.c#L111) · `c` · L111
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smemory-c-l149-ilu-squeryspace"></a>[`ilu_sQuerySpace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smemory.c#L149) · `c` · L149
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smemory-c-l189-slumeminit"></a>[`sLUMemInit`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smemory.c#L189) · `c` · L189
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smemory-c-l340-sluworkinit"></a>[`sLUWorkInit`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smemory.c#L340) · `c` · L340
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smemory-c-l391-ssetrwork"></a>[`sSetRWork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smemory.c#L391) · `c` · L391
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smemory-c-l407-sluworkfree"></a>[`sLUWorkFree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smemory.c#L407) · `c` · L407
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smemory-c-l429-slumemxpand"></a>[`sLUMemXpand`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smemory.c#L429) · `c` · L429
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smemory-c-l482-copy-mem-float"></a>[`copy_mem_float`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smemory.c#L482) · `c` · L482
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smemory-c-l493-sexpand"></a>[`sexpand`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smemory.c#L493) · `c` · L493
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smemory-c-l624-sstackcompress"></a>[`sStackCompress`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smemory.c#L624) · `c` · L624
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smemory-c-l680-sallocatea"></a>[`sallocateA`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smemory.c#L680) · `c` · L680
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smemory-c-l689-floatmalloc"></a>[`floatMalloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smemory.c#L689) · `c` · L689
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smemory-c-l699-floatcalloc"></a>[`floatCalloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smemory.c#L699) · `c` · L699
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smemory-c-l713-smemory-usage"></a>[`smemory_usage`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smemory.c#L713) · `c` · L713

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-smyblas2-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/smyblas2.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smyblas2.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smyblas2-c-l38-slsolve"></a>[`slsolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smyblas2.c#L38) · `c` · L38
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smyblas2-c-l136-susolve"></a>[`susolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smyblas2.c#L136) · `c` · L136
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-smyblas2-c-l162-smatvec"></a>[`smatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/smyblas2.c#L162) · `c` · L162

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-sp_coletree-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/sp_coletree.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sp_coletree.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sp_coletree-c-l60-mxcallocint"></a>[`mxCallocInt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sp_coletree.c#L60) · `c` · L60
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sp_coletree-c-l74-initialize-disjoint-sets"></a>[`initialize_disjoint_sets`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sp_coletree.c#L74) · `c` · L74
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sp_coletree-c-l84-make-set"></a>[`make_set`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sp_coletree.c#L84) · `c` · L84
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sp_coletree-c-l95-link"></a>[`link`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sp_coletree.c#L95) · `c` · L95
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sp_coletree-c-l108-find"></a>[`find`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sp_coletree.c#L108) · `c` · L108
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sp_coletree-c-l129-find"></a>[`find`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sp_coletree.c#L129) · `c` · L129
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sp_coletree-c-l140-finalize-disjoint-sets"></a>[`finalize_disjoint_sets`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sp_coletree.c#L140) · `c` · L140
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sp_coletree-c-l169-sp-coletree"></a>[`sp_coletree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sp_coletree.c#L169) · `c` · L169
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sp_coletree-c-l249-etdfs"></a>[`etdfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sp_coletree.c#L249) · `c` · L249
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sp_coletree-c-l271-nr-etdfs"></a>[`nr_etdfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sp_coletree.c#L271) · `c` · L271
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sp_coletree-c-l324-treepostorder"></a>[`TreePostorder`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sp_coletree.c#L324) · `c` · L324
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sp_coletree-c-l392-sp-symetree"></a>[`sp_symetree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sp_coletree.c#L392) · `c` · L392

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-sp_ienv-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/sp_ienv.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sp_ienv.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sp_ienv-c-l69-sp-ienv"></a>[`sp_ienv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sp_ienv.c#L69) · `c` · L69

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-sp_preorder-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/sp_preorder.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sp_preorder.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sp_preorder-c-l73-sp-preorder"></a>[`sp_preorder`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sp_preorder.c#L73) · `c` · L73

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-spanel_bmod-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/spanel_bmod.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/spanel_bmod.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-spanel_bmod-c-l60-spanel-bmod"></a>[`spanel_bmod`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/spanel_bmod.c#L60) · `c` · L60

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-spanel_dfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/spanel_dfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/spanel_dfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-spanel_dfs-c-l68-spanel-dfs"></a>[`spanel_dfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/spanel_dfs.c#L68) · `c` · L68

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-spivotl-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/spivotL.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/spivotL.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-spivotl-c-l66-spivotl"></a>[`spivotL`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/spivotL.c#L66) · `c` · L66

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-spivotgrowth-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/spivotgrowth.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/spivotgrowth.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-spivotgrowth-c-l58-spivotgrowth"></a>[`sPivotGrowth`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/spivotgrowth.c#L58) · `c` · L58

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-sprunel-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/spruneL.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/spruneL.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sprunel-c-l47-sprunel"></a>[`spruneL`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/spruneL.c#L47) · `c` · L47

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-sreadmm-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadMM.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadMM.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sreadmm-c-l35-sreadmm"></a>[`sreadMM`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadMM.c#L35) · `c` · L35
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sreadmm-c-l226-sreadrhs"></a>[`sreadrhs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadMM.c#L226) · `c` · L226

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-sreadhb-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadhb.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadhb.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sreadhb-c-l93-sdumpline"></a>[`sDumpLine`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadhb.c#L93) · `c` · L93
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sreadhb-c-l100-sparseintformat"></a>[`sParseIntFormat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadhb.c#L100) · `c` · L100
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sreadhb-c-l113-sparsefloatformat"></a>[`sParseFloatFormat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadhb.c#L113) · `c` · L113
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sreadhb-c-l140-readvector"></a>[`ReadVector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadhb.c#L140) · `c` · L140
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sreadhb-c-l160-sreadvalues"></a>[`sReadValues`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadhb.c#L160) · `c` · L160
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sreadhb-c-l190-formfulla"></a>[`FormFullA`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadhb.c#L190) · `c` · L190
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sreadhb-c-l282-sreadhb"></a>[`sreadhb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadhb.c#L282) · `c` · L282

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-sreadrb-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadrb.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadrb.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sreadrb-c-l89-sdumpline"></a>[`sDumpLine`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadrb.c#L89) · `c` · L89
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sreadrb-c-l96-sparseintformat"></a>[`sParseIntFormat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadrb.c#L96) · `c` · L96
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sreadrb-c-l109-sparsefloatformat"></a>[`sParseFloatFormat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadrb.c#L109) · `c` · L109
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sreadrb-c-l136-readvector"></a>[`ReadVector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadrb.c#L136) · `c` · L136
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sreadrb-c-l156-sreadvalues"></a>[`sReadValues`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadrb.c#L156) · `c` · L156
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sreadrb-c-l188-formfulla"></a>[`FormFullA`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadrb.c#L188) · `c` · L188
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sreadrb-c-l280-sreadrb"></a>[`sreadrb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadrb.c#L280) · `c` · L280

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-sreadtriple-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadtriple.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadtriple.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sreadtriple-c-l25-sreadtriple"></a>[`sreadtriple`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadtriple.c#L25) · `c` · L25
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sreadtriple-c-l141-sreadrhs"></a>[`sreadrhs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sreadtriple.c#L141) · `c` · L141

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ssnode_bmod-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ssnode_bmod.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ssnode_bmod.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ssnode_bmod-c-l40-ssnode-bmod"></a>[`ssnode_bmod`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ssnode_bmod.c#L40) · `c` · L40

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ssnode_dfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ssnode_dfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ssnode_dfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ssnode_dfs-c-l54-ssnode-dfs"></a>[`ssnode_dfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ssnode_dfs.c#L54) · `c` · L54

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ssp_blas2-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ssp_blas2.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ssp_blas2.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ssp_blas2-c-l85-sp-strsv"></a>[`sp_strsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ssp_blas2.c#L85) · `c` · L85
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ssp_blas2-c-l375-sp-sgemv"></a>[`sp_sgemv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ssp_blas2.c#L375) · `c` · L375

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-ssp_blas3-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/ssp_blas3.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ssp_blas3.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-ssp_blas3-c-l125-sp-sgemm"></a>[`sp_sgemm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/ssp_blas3.c#L125) · `c` · L125

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-superlu_config-h-in"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/superlu_config.h.in`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/superlu_config.h.in)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-superlu_enum_consts-h"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/superlu_enum_consts.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/superlu_enum_consts.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-superlu_timer-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/superlu_timer.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/superlu_timer.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-superlu_timer-c-l32-superlu-timer"></a>[`SuperLU_timer_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/superlu_timer.c#L32) · `c` · L32
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-superlu_timer-c-l40-superlu-timer"></a>[`SuperLU_timer_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/superlu_timer.c#L40) · `c` · L40
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-superlu_timer-c-l61-superlu-timer"></a>[`SuperLU_timer_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/superlu_timer.c#L61) · `c` · L61
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-superlu_timer-c-l88-superlu-timer"></a>[`SuperLU_timer_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/superlu_timer.c#L88) · `c` · L88

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-supermatrix-h"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/supermatrix.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/supermatrix.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-sutil-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/sutil.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sutil.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sutil-c-l38-screate-compcol-matrix"></a>[`sCreate_CompCol_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sutil.c#L38) · `c` · L38
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sutil-c-l59-screate-comprow-matrix"></a>[`sCreate_CompRow_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sutil.c#L59) · `c` · L59
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sutil-c-l81-scopy-compcol-matrix"></a>[`sCopy_CompCol_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sutil.c#L81) · `c` · L81
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sutil-c-l102-screate-dense-matrix"></a>[`sCreate_Dense_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sutil.c#L102) · `c` · L102
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sutil-c-l120-scopy-dense-matrix"></a>[`sCopy_Dense_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sutil.c#L120) · `c` · L120
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sutil-c-l133-screate-supernode-matrix"></a>[`sCreate_SuperNode_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sutil.c#L133) · `c` · L133
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sutil-c-l163-scomprow-to-compcol"></a>[`sCompRow_to_CompCol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sutil.c#L163) · `c` · L163
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sutil-c-l201-sprint-compcol-matrix"></a>[`sPrint_CompCol_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sutil.c#L201) · `c` · L201
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sutil-c-l225-sprint-supernode-matrix"></a>[`sPrint_SuperNode_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sutil.c#L225) · `c` · L225
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sutil-c-l275-sprint-dense-matrix"></a>[`sPrint_Dense_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sutil.c#L275) · `c` · L275
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sutil-c-l297-sprint-lu-col"></a>[`sprint_lu_col`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sutil.c#L297) · `c` · L297
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sutil-c-l339-scheck-tempv"></a>[`scheck_tempv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sutil.c#L339) · `c` · L339
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sutil-c-l353-sgenxtrue"></a>[`sGenXtrue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sutil.c#L353) · `c` · L353
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sutil-c-l365-sfillrhs"></a>[`sFillRHS`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sutil.c#L365) · `c` · L365
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sutil-c-l392-sfill"></a>[`sfill`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sutil.c#L392) · `c` · L392
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sutil-c-l403-sinf-norm-error"></a>[`sinf_norm_error`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sutil.c#L403) · `c` · L403
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sutil-c-l428-sprintperf"></a>[`sPrintPerf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sutil.c#L428) · `c` · L428
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-sutil-c-l472-print-float-vec"></a>[`print_float_vec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/sutil.c#L472) · `c` · L472

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-util-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l41-superlu-abort-and-exit"></a>[`superlu_abort_and_exit`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L41) · `c` · L41
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l51-set-default-options"></a>[`set_default_options`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L51) · `c` · L51
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l69-ilu-set-default-options"></a>[`ilu_set_default_options`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L69) · `c` · L69
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l89-print-options"></a>[`print_options`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L89) · `c` · L89
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l108-print-ilu-options"></a>[`print_ilu_options`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L108) · `c` · L108
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l127-destroy-supermatrix-store"></a>[`Destroy_SuperMatrix_Store`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L127) · `c` · L127
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l139-destroy-compcol-matrix"></a>[`Destroy_CompCol_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L139) · `c` · L139
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l154-destroy-comprow-matrix"></a>[`Destroy_CompRow_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L154) · `c` · L154
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l169-destroy-supernode-matrix"></a>[`Destroy_SuperNode_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L169) · `c` · L169
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l187-destroy-compcol-permuted"></a>[`Destroy_CompCol_Permuted`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L187) · `c` · L187
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l201-destroy-dense-matrix"></a>[`Destroy_Dense_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L201) · `c` · L201
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l211-resetrep-col"></a>[`resetrep_col`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L211) · `c` · L211
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l224-countnz"></a>[`countnz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L224) · `c` · L224
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l268-ilu-countnz"></a>[`ilu_countnz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L268) · `c` · L268
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l305-fixupl"></a>[`fixupL`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L305) · `c` · L305
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l342-print-panel-seg"></a>[`print_panel_seg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L342) · `c` · L342
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l360-statinit"></a>[`StatInit`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L360) · `c` · L360
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l399-statprint"></a>[`StatPrint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L399) · `c` · L399
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l427-statfree"></a>[`StatFree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L427) · `c` · L427
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l443-lufactflops"></a>[`LUFactFlops`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L443) · `c` · L443
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l457-lusolveflops"></a>[`LUSolveFlops`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L457) · `c` · L457
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l469-ifill"></a>[`ifill`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L469) · `c` · L469
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l479-super-stats"></a>[`super_stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L479) · `c` · L479
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l515-spasize"></a>[`SpaSize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L515) · `c` · L515
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l520-densesize"></a>[`DenseSize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L520) · `c` · L520
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l527-check-repfnz"></a>[`check_repfnz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L527) · `c` · L527
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l547-printsumm"></a>[`PrintSumm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L547) · `c` · L547
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l566-print-int-vec"></a>[`print_int_vec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L566) · `c` · L566
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l582-slu-printint10"></a>[`slu_PrintInt10`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L582) · `c` · L582
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-util-c-l601-check-perm"></a>[`check_perm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/util.c#L601) · `c` · L601

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zcolumn_bmod-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zcolumn_bmod.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zcolumn_bmod.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zcolumn_bmod-c-l51-zcolumn-bmod"></a>[`zcolumn_bmod`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zcolumn_bmod.c#L51) · `c` · L51

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zcolumn_dfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zcolumn_dfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zcolumn_dfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zcolumn_dfs-c-l75-zcolumn-dfs"></a>[`zcolumn_dfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zcolumn_dfs.c#L75) · `c` · L75

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zcopy_to_ucol-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zcopy_to_ucol.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zcopy_to_ucol.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zcopy_to_ucol-c-l35-zcopy-to-ucol"></a>[`zcopy_to_ucol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zcopy_to_ucol.c#L35) · `c` · L35

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zdiagonal-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zdiagonal.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zdiagonal.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zdiagonal-c-l24-zfill-diag"></a>[`zfill_diag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zdiagonal.c#L24) · `c` · L24
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zdiagonal-c-l75-zdominate"></a>[`zdominate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zdiagonal.c#L75) · `c` · L75

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zgscon-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgscon.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgscon.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zgscon-c-l84-zgscon"></a>[`zgscon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgscon.c#L84) · `c` · L84

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zgsequ-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgsequ.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgsequ.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zgsequ-c-l93-zgsequ"></a>[`zgsequ`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgsequ.c#L93) · `c` · L93

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zgsisx-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgsisx.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgsisx.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zgsisx-c-l403-zgsisx"></a>[`zgsisx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgsisx.c#L403) · `c` · L403

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zgsitrf-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgsitrf.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgsitrf.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zgsitrf-c-l187-zgsitrf"></a>[`zgsitrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgsitrf.c#L187) · `c` · L187

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zgsrfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgsrfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgsrfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zgsrfs-c-l140-zgsrfs"></a>[`zgsrfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgsrfs.c#L140) · `c` · L140

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zgssv-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgssv.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgssv.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zgssv-c-l143-zgssv"></a>[`zgssv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgssv.c#L143) · `c` · L143

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zgssvx-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgssvx.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgssvx.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zgssvx-c-l357-zgssvx"></a>[`zgssvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgssvx.c#L357) · `c` · L357

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zgstrf-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgstrf.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgstrf.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zgstrf-c-l200-zgstrf"></a>[`zgstrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgstrf.c#L200) · `c` · L200

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zgstrs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgstrs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgstrs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zgstrs-c-l92-zgstrs"></a>[`zgstrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgstrs.c#L92) · `c` · L92
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zgstrs-c-l346-zprint-soln"></a>[`zprint_soln`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zgstrs.c#L346) · `c` · L346

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zlacon2-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zlacon2.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zlacon2.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zlacon2-c-l89-zlacon2"></a>[`zlacon2_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zlacon2.c#L89) · `c` · L89

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zlangs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zlangs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zlangs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zlangs-c-l71-zlangs"></a>[`zlangs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zlangs.c#L71) · `c` · L71

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zlaqgs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zlaqgs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zlaqgs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zlaqgs-c-l91-zlaqgs"></a>[`zlaqgs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zlaqgs.c#L91) · `c` · L91

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zldperm-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zldperm.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zldperm.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zldperm-c-l96-zldperm"></a>[`zldperm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zldperm.c#L96) · `c` · L96

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zmemory-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmemory-c-l40-stackfull"></a>[`StackFull`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c#L40) · `macro` · L40
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmemory-c-l41-notdoublealign"></a>[`NotDoubleAlign`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c#L41) · `macro` · L41
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmemory-c-l42-doublealign"></a>[`DoubleAlign`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c#L42) · `macro` · L42
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmemory-c-l43-tempspace"></a>[`TempSpace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c#L43) · `macro` · L43
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmemory-c-l45-reduce"></a>[`Reduce`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c#L45) · `macro` · L45
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmemory-c-l55-zsetupspace"></a>[`zSetupSpace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c#L55) · `c` · L55
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmemory-c-l71-zuser-malloc"></a>[`zuser_malloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c#L71) · `c` · L71
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmemory-c-l90-zuser-free"></a>[`zuser_free`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c#L90) · `c` · L90
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmemory-c-l111-zqueryspace"></a>[`zQuerySpace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c#L111) · `c` · L111
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmemory-c-l149-ilu-zqueryspace"></a>[`ilu_zQuerySpace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c#L149) · `c` · L149
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmemory-c-l189-zlumeminit"></a>[`zLUMemInit`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c#L189) · `c` · L189
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmemory-c-l340-zluworkinit"></a>[`zLUWorkInit`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c#L340) · `c` · L340
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmemory-c-l391-zsetrwork"></a>[`zSetRWork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c#L391) · `c` · L391
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmemory-c-l407-zluworkfree"></a>[`zLUWorkFree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c#L407) · `c` · L407
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmemory-c-l429-zlumemxpand"></a>[`zLUMemXpand`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c#L429) · `c` · L429
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmemory-c-l482-copy-mem-doublecomplex"></a>[`copy_mem_doublecomplex`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c#L482) · `c` · L482
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmemory-c-l493-zexpand"></a>[`zexpand`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c#L493) · `c` · L493
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmemory-c-l624-zstackcompress"></a>[`zStackCompress`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c#L624) · `c` · L624
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmemory-c-l680-zallocatea"></a>[`zallocateA`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c#L680) · `c` · L680
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmemory-c-l689-doublecomplexmalloc"></a>[`doublecomplexMalloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c#L689) · `c` · L689
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmemory-c-l699-doublecomplexcalloc"></a>[`doublecomplexCalloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c#L699) · `c` · L699
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmemory-c-l713-zmemory-usage"></a>[`zmemory_usage`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmemory.c#L713) · `c` · L713

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zmyblas2-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmyblas2.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmyblas2.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmyblas2-c-l39-zlsolve"></a>[`zlsolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmyblas2.c#L39) · `c` · L39
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmyblas2-c-l116-zusolve"></a>[`zusolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmyblas2.c#L116) · `c` · L116
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zmyblas2-c-l143-zmatvec"></a>[`zmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zmyblas2.c#L143) · `c` · L143

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zpanel_bmod-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zpanel_bmod.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zpanel_bmod.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zpanel_bmod-c-l60-zpanel-bmod"></a>[`zpanel_bmod`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zpanel_bmod.c#L60) · `c` · L60

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zpanel_dfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zpanel_dfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zpanel_dfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zpanel_dfs-c-l68-zpanel-dfs"></a>[`zpanel_dfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zpanel_dfs.c#L68) · `c` · L68

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zpivotl-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zpivotL.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zpivotL.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zpivotl-c-l66-zpivotl"></a>[`zpivotL`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zpivotL.c#L66) · `c` · L66

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zpivotgrowth-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zpivotgrowth.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zpivotgrowth.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zpivotgrowth-c-l58-zpivotgrowth"></a>[`zPivotGrowth`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zpivotgrowth.c#L58) · `c` · L58

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zprunel-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zpruneL.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zpruneL.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zprunel-c-l47-zprunel"></a>[`zpruneL`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zpruneL.c#L47) · `c` · L47

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zreadmm-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadMM.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadMM.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zreadmm-c-l35-zreadmm"></a>[`zreadMM`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadMM.c#L35) · `c` · L35
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zreadmm-c-l226-zreadrhs"></a>[`zreadrhs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadMM.c#L226) · `c` · L226

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zreadhb-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadhb.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadhb.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zreadhb-c-l93-zdumpline"></a>[`zDumpLine`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadhb.c#L93) · `c` · L93
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zreadhb-c-l100-zparseintformat"></a>[`zParseIntFormat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadhb.c#L100) · `c` · L100
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zreadhb-c-l113-zparsefloatformat"></a>[`zParseFloatFormat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadhb.c#L113) · `c` · L113
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zreadhb-c-l140-readvector"></a>[`ReadVector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadhb.c#L140) · `c` · L140
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zreadhb-c-l161-zreadvalues"></a>[`zReadValues`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadhb.c#L161) · `c` · L161
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zreadhb-c-l200-formfulla"></a>[`FormFullA`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadhb.c#L200) · `c` · L200
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zreadhb-c-l292-zreadhb"></a>[`zreadhb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadhb.c#L292) · `c` · L292

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zreadrb-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadrb.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadrb.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zreadrb-c-l89-zdumpline"></a>[`zDumpLine`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadrb.c#L89) · `c` · L89
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zreadrb-c-l96-zparseintformat"></a>[`zParseIntFormat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadrb.c#L96) · `c` · L96
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zreadrb-c-l109-zparsefloatformat"></a>[`zParseFloatFormat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadrb.c#L109) · `c` · L109
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zreadrb-c-l136-readvector"></a>[`ReadVector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadrb.c#L136) · `c` · L136
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zreadrb-c-l157-zreadvalues"></a>[`zReadValues`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadrb.c#L157) · `c` · L157
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zreadrb-c-l197-formfulla"></a>[`FormFullA`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadrb.c#L197) · `c` · L197
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zreadrb-c-l289-zreadrb"></a>[`zreadrb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadrb.c#L289) · `c` · L289

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zreadtriple-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadtriple.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadtriple.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zreadtriple-c-l25-zreadtriple"></a>[`zreadtriple`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadtriple.c#L25) · `c` · L25
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zreadtriple-c-l141-zreadrhs"></a>[`zreadrhs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zreadtriple.c#L141) · `c` · L141

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zsnode_bmod-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zsnode_bmod.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zsnode_bmod.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zsnode_bmod-c-l40-zsnode-bmod"></a>[`zsnode_bmod`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zsnode_bmod.c#L40) · `c` · L40

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zsnode_dfs-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zsnode_dfs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zsnode_dfs.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zsnode_dfs-c-l54-zsnode-dfs"></a>[`zsnode_dfs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zsnode_dfs.c#L54) · `c` · L54

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zsp_blas2-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zsp_blas2.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zsp_blas2.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zsp_blas2-c-l85-sp-ztrsv"></a>[`sp_ztrsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zsp_blas2.c#L85) · `c` · L85
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zsp_blas2-c-l463-sp-zgemv"></a>[`sp_zgemv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zsp_blas2.c#L463) · `c` · L463

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zsp_blas3-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zsp_blas3.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zsp_blas3.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zsp_blas3-c-l125-sp-zgemm"></a>[`sp_zgemm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zsp_blas3.c#L125) · `c` · L125

<a id="file-scipy-sparse-linalg-_dsolve-superlu-src-zutil-c"></a>

## [`scipy/sparse/linalg/_dsolve/SuperLU/SRC/zutil.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zutil.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zutil-c-l38-zcreate-compcol-matrix"></a>[`zCreate_CompCol_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zutil.c#L38) · `c` · L38
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zutil-c-l59-zcreate-comprow-matrix"></a>[`zCreate_CompRow_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zutil.c#L59) · `c` · L59
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zutil-c-l81-zcopy-compcol-matrix"></a>[`zCopy_CompCol_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zutil.c#L81) · `c` · L81
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zutil-c-l102-zcreate-dense-matrix"></a>[`zCreate_Dense_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zutil.c#L102) · `c` · L102
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zutil-c-l120-zcopy-dense-matrix"></a>[`zCopy_Dense_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zutil.c#L120) · `c` · L120
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zutil-c-l133-zcreate-supernode-matrix"></a>[`zCreate_SuperNode_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zutil.c#L133) · `c` · L133
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zutil-c-l163-zcomprow-to-compcol"></a>[`zCompRow_to_CompCol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zutil.c#L163) · `c` · L163
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zutil-c-l201-zprint-compcol-matrix"></a>[`zPrint_CompCol_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zutil.c#L201) · `c` · L201
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zutil-c-l225-zprint-supernode-matrix"></a>[`zPrint_SuperNode_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zutil.c#L225) · `c` · L225
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zutil-c-l276-zprint-dense-matrix"></a>[`zPrint_Dense_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zutil.c#L276) · `c` · L276
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zutil-c-l298-zprint-lu-col"></a>[`zprint_lu_col`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zutil.c#L298) · `c` · L298
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zutil-c-l340-zcheck-tempv"></a>[`zcheck_tempv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zutil.c#L340) · `c` · L340
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zutil-c-l354-zgenxtrue"></a>[`zGenXtrue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zutil.c#L354) · `c` · L354
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zutil-c-l367-zfillrhs"></a>[`zFillRHS`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zutil.c#L367) · `c` · L367
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zutil-c-l394-zfill"></a>[`zfill`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zutil.c#L394) · `c` · L394
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zutil-c-l405-zinf-norm-error"></a>[`zinf_norm_error`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zutil.c#L405) · `c` · L405
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zutil-c-l432-zprintperf"></a>[`zPrintPerf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zutil.c#L432) · `c` · L432
- [ ] <a id="scipy-sparse-linalg-_dsolve-superlu-src-zutil-c-l476-print-doublecomplex-vec"></a>[`print_doublecomplex_vec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/SuperLU/SRC/zutil.c#L476) · `c` · L476

<a id="file-scipy-sparse-linalg-_dsolve-__init__-py"></a>

## [`scipy/sparse/linalg/_dsolve/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/__init__.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_dsolve-_add_newdocs-py"></a>

## [`scipy/sparse/linalg/_dsolve/_add_newdocs.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_add_newdocs.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_dsolve-_superlu_utils-c"></a>

## [`scipy/sparse/linalg/_dsolve/_superlu_utils.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superlu_utils.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-_superlu_utils-c-l18-get-tls-global"></a>[`get_tls_global`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superlu_utils.c#L18) · `c` · L18
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superlu_utils-c-l53-superlu-python-jmpbuf"></a>[`superlu_python_jmpbuf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superlu_utils.c#L53) · `c` · L53
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superlu_utils-c-l65-superlu-python-module-abort"></a>[`superlu_python_module_abort`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superlu_utils.c#L65) · `c` · L65
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superlu_utils-c-l91-superlu-python-module-malloc"></a>[`superlu_python_module_malloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superlu_utils.c#L91) · `c` · L91
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superlu_utils-c-l128-superlu-python-module-free"></a>[`superlu_python_module_free`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superlu_utils.c#L128) · `c` · L128
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superlu_utils-c-l160-superluglobal-dealloc"></a>[`SuperLUGlobal_dealloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superlu_utils.c#L160) · `c` · L160
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superlu_utils-c-l231-input-error"></a>[`input_error`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superlu_utils.c#L231) · `c` · L231
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superlu_utils-c-l240-mc64id"></a>[`mc64id_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superlu_utils.c#L240) · `c` · L240
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superlu_utils-c-l245-mc64ad"></a>[`mc64ad_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superlu_utils.c#L245) · `c` · L245

<a id="file-scipy-sparse-linalg-_dsolve-_superlumodule-c"></a>

## [`scipy/sparse/linalg/_dsolve/_superlumodule.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superlumodule.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-_superlumodule-c-l26-xdestroy-supermatrix-store"></a>[`XDestroy_SuperMatrix_Store`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superlumodule.c#L26) · `c` · L26
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superlumodule-c-l32-xdestroy-supernode-matrix"></a>[`XDestroy_SuperNode_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superlumodule.c#L32) · `c` · L32
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superlumodule-c-l40-xdestroy-compcol-matrix"></a>[`XDestroy_CompCol_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superlumodule.c#L40) · `c` · L40
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superlumodule-c-l48-xdestroy-compcol-permuted"></a>[`XDestroy_CompCol_Permuted`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superlumodule.c#L48) · `c` · L48
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superlumodule-c-l56-xstatfree"></a>[`XStatFree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superlumodule.c#L56) · `c` · L56
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superlumodule-c-l72-py-gssv"></a>[`Py_gssv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superlumodule.c#L72) · `c` · L72
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superlumodule-c-l203-py-gstrf"></a>[`Py_gstrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superlumodule.c#L203) · `c` · L203
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superlumodule-c-l267-py-gstrs"></a>[`Py_gstrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superlumodule.c#L267) · `c` · L267
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superlumodule-c-l500-superlu-module-exec"></a>[`_superlu_module_exec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superlumodule.c#L500) · `c` · L500
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superlumodule-c-l533-pyinit-superlu"></a>[`PyInit__superlu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superlumodule.c#L533) · `c` · L533

<a id="file-scipy-sparse-linalg-_dsolve-_superluobject-c"></a>

## [`scipy/sparse/linalg/_dsolve/_superluobject.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c)

- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l21-superlu-solve"></a>[`SuperLU_solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L21) · `c` · L21
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l122-superlu-dealloc"></a>[`SuperLU_dealloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L122) · `c` · L122
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l139-superlu-getter"></a>[`SuperLU_getter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L139) · `c` · L139
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l279-densesuper-from-numeric"></a>[`DenseSuper_from_Numeric`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L279) · `c` · L279
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l335-nrformat-from-spmatrix"></a>[`NRFormat_from_spMatrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L335) · `c` · L335
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l343-ncformat-from-spmatrix"></a>[`NCFormat_from_spMatrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L343) · `c` · L343
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l360-sparseformat-from-spmatrix"></a>[`SparseFormat_from_spMatrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L360) · `c` · L360
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l444-lu-to-csc-matrix"></a>[`LU_to_csc_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L444) · `c` · L444
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l476-create-1d-array"></a>[`CREATE_1D_ARRAY`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L476) · `macro` · L476
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l566-lu-to-csc"></a>[`LU_to_csc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L566) · `c` · L566
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l593-is-zero"></a>[`IS_ZERO`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L593) · `macro` · L593
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l688-newsuperluobject"></a>[`newSuperLUObject`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L688) · `c` · L688
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l839-enum-check-finish"></a>[`ENUM_CHECK_FINISH`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L839) · `macro` · L839
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l844-enum-check-name"></a>[`ENUM_CHECK_NAME`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L844) · `macro` · L844
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l851-enum-check"></a>[`ENUM_CHECK`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L851) · `macro` · L851
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l856-my-strxcmp"></a>[`my_strxcmp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L856) · `c` · L856
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l875-yes-no-cvt"></a>[`yes_no_cvt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L875) · `c` · L875
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l893-fact-cvt"></a>[`fact_cvt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L893) · `c` · L893
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l903-rowperm-cvt"></a>[`rowperm_cvt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L903) · `c` · L903
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l911-colperm-cvt"></a>[`colperm_cvt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L911) · `c` · L911
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l922-trans-cvt"></a>[`trans_cvt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L922) · `c` · L922
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l934-iterrefine-cvt"></a>[`iterrefine_cvt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L934) · `c` · L934
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l947-norm-cvt"></a>[`norm_cvt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L947) · `c` · L947
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l956-milu-cvt"></a>[`milu_cvt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L956) · `c` · L956
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l966-droprule-one-cvt"></a>[`droprule_one_cvt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L966) · `c` · L966
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l979-droprule-cvt"></a>[`droprule_cvt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L979) · `c` · L979
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l1039-double-cvt"></a>[`double_cvt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L1039) · `c` · L1039
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l1049-int-cvt"></a>[`int_cvt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L1049) · `c` · L1049
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-c-l1059-set-superlu-options-from-dict"></a>[`set_superlu_options_from_dict`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.c#L1059) · `c` · L1059

<a id="file-scipy-sparse-linalg-_dsolve-_superluobject-h"></a>

## [`scipy/sparse/linalg/_dsolve/_superluobject.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.h)

- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-h-l26-check-integer"></a>[`_CHECK_INTEGER`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.h#L26) · `macro` · L26
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-h-l96-check-slu-type"></a>[`CHECK_SLU_TYPE`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.h#L96) · `macro` · L96
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-h-l99-type-generic-func"></a>[`TYPE_GENERIC_FUNC`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.h#L99) · `macro` · L99
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-h-l114-slu-typecode-to-npy"></a>[`SLU_TYPECODE_TO_NPY`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.h#L114) · `macro` · L114
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-h-l120-npy-typecode-to-slu"></a>[`NPY_TYPECODE_TO_SLU`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.h#L120) · `macro` · L120
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-h-l169-gstrf"></a>[`gstrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.h#L169) · `compiled` · L169
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-h-l170-gsitrf"></a>[`gsitrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.h#L170) · `compiled` · L170
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-h-l171-gstrs"></a>[`gstrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.h#L171) · `compiled` · L171
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-h-l172-gssv"></a>[`gssv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.h#L172) · `compiled` · L172
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-h-l173-create-dense-matrix"></a>[`Create_Dense_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.h#L173) · `compiled` · L173
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-h-l174-create-comprow-matrix"></a>[`Create_CompRow_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.h#L174) · `compiled` · L174
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-h-l175-create-compcol-matrix"></a>[`Create_CompCol_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.h#L175) · `compiled` · L175
- [ ] <a id="scipy-sparse-linalg-_dsolve-_superluobject-h-l176-create-supernode-matrix"></a>[`Create_SuperNode_Matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/_superluobject.h#L176) · `compiled` · L176

<a id="file-scipy-sparse-linalg-_dsolve-linsolve-py"></a>

## [`scipy/sparse/linalg/_dsolve/linsolve.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/linsolve.py)

- [ ] <a id="scipy-sparse-linalg-_dsolve-linsolve-py-l28-matrixrankwarning"></a>[`MatrixRankWarning`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/linsolve.py#L28) · `class` · L28
- [ ] <a id="scipy-sparse-linalg-_dsolve-linsolve-py-l33-use-solver"></a>[`use_solver`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/linsolve.py#L33) · `function` · L33
- [ ] <a id="scipy-sparse-linalg-_dsolve-linsolve-py-l103-get-umf-family"></a>[`_get_umf_family`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/linsolve.py#L103) · `function` · L103
- [ ] <a id="scipy-sparse-linalg-_dsolve-linsolve-py-l137-spsolve"></a>[`spsolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/linsolve.py#L137) · `function` · L137
- [ ] <a id="scipy-sparse-linalg-_dsolve-linsolve-py-l340-splu"></a>[`splu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/linsolve.py#L340) · `function` · L340
- [ ] <a id="scipy-sparse-linalg-_dsolve-linsolve-py-l414-splu-csc-construct-func"></a>[`splu.csc_construct_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/linsolve.py#L414) · `nested` · L414
- [ ] <a id="scipy-sparse-linalg-_dsolve-linsolve-py-l449-spilu"></a>[`spilu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/linsolve.py#L449) · `function` · L449
- [ ] <a id="scipy-sparse-linalg-_dsolve-linsolve-py-l550-spilu-csc-construct-func"></a>[`spilu.csc_construct_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/linsolve.py#L550) · `nested` · L550
- [ ] <a id="scipy-sparse-linalg-_dsolve-linsolve-py-l587-factorized"></a>[`factorized`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/linsolve.py#L587) · `function` · L587
- [ ] <a id="scipy-sparse-linalg-_dsolve-linsolve-py-l644-factorized-solve"></a>[`factorized.solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/linsolve.py#L644) · `nested` · L644
- [ ] <a id="scipy-sparse-linalg-_dsolve-linsolve-py-l656-spsolve-triangular"></a>[`spsolve_triangular`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/linsolve.py#L656) · `function` · L656
- [ ] <a id="scipy-sparse-linalg-_dsolve-linsolve-py-l797-is-sptriangular"></a>[`is_sptriangular`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/linsolve.py#L797) · `function` · L797
- [ ] <a id="scipy-sparse-linalg-_dsolve-linsolve-py-l878-spbandwidth"></a>[`spbandwidth`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/linsolve.py#L878) · `function` · L878

<a id="file-scipy-sparse-linalg-_dsolve-scipy_slu_blas_config-h"></a>

## [`scipy/sparse/linalg/_dsolve/scipy_slu_blas_config.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/scipy_slu_blas_config.h)

- [ ] <a id="scipy-sparse-linalg-_dsolve-scipy_slu_blas_config-h-l28-slu-concat4"></a>[`SLU_CONCAT4`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/scipy_slu_blas_config.h#L28) · `macro` · L28
- [ ] <a id="scipy-sparse-linalg-_dsolve-scipy_slu_blas_config-h-l29-slu-expand4"></a>[`SLU_EXPAND4`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/scipy_slu_blas_config.h#L29) · `macro` · L29
- [ ] <a id="scipy-sparse-linalg-_dsolve-scipy_slu_blas_config-h-l33-slu-blas-func"></a>[`SLU_BLAS_FUNC`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/scipy_slu_blas_config.h#L33) · `macro` · L33
- [ ] <a id="scipy-sparse-linalg-_dsolve-scipy_slu_blas_config-h-l36-slu-blas-func"></a>[`SLU_BLAS_FUNC`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/scipy_slu_blas_config.h#L36) · `macro` · L36

<a id="file-scipy-sparse-linalg-_dsolve-scipy_slu_config-h"></a>

## [`scipy/sparse/linalg/_dsolve/scipy_slu_config.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_dsolve/scipy_slu_config.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_eigen-__init__-py"></a>

## [`scipy/sparse/linalg/_eigen/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/__init__.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_eigen-_svds-py"></a>

## [`scipy/sparse/linalg/_eigen/_svds.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/_svds.py)

- [ ] <a id="scipy-sparse-linalg-_eigen-_svds-py-l14-herm"></a>[`_herm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/_svds.py#L14) · `function` · L14
- [ ] <a id="scipy-sparse-linalg-_eigen-_svds-py-l18-iv"></a>[`_iv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/_svds.py#L18) · `function` · L18
- [ ] <a id="scipy-sparse-linalg-_eigen-_svds-py-l99-svds"></a>[`svds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/_svds.py#L99) · `function` · L99
- [ ] <a id="scipy-sparse-linalg-_eigen-_svds-py-l453-svds-matvec-xh-x"></a>[`svds.matvec_XH_X`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/_svds.py#L453) · `nested` · L453
- [ ] <a id="scipy-sparse-linalg-_eigen-_svds-py-l456-svds-matmat-xh-x"></a>[`svds.matmat_XH_X`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/_svds.py#L456) · `nested` · L456

<a id="file-scipy-sparse-linalg-_eigen-_svds_doc-py"></a>

## [`scipy/sparse/linalg/_eigen/_svds_doc.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/_svds_doc.py)

- [ ] <a id="scipy-sparse-linalg-_eigen-_svds_doc-py-l1-svds-arpack-doc"></a>[`_svds_arpack_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/_svds_doc.py#L1) · `function` · L1
- [ ] <a id="scipy-sparse-linalg-_eigen-_svds_doc-py-l129-svds-lobpcg-doc"></a>[`_svds_lobpcg_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/_svds_doc.py#L129) · `function` · L129
- [ ] <a id="scipy-sparse-linalg-_eigen-_svds_doc-py-l254-svds-propack-doc"></a>[`_svds_propack_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/_svds_doc.py#L254) · `function` · L254

<a id="file-scipy-sparse-linalg-_eigen-arpack-__init__-py"></a>

## [`scipy/sparse/linalg/_eigen/arpack/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/__init__.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c"></a>

## [`scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c)

- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l14-arnaud-pylong-as"></a>[`ARNAUD_PyLong_As`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L14) · `macro` · L14
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l15-arnaud-pylong-from"></a>[`ARNAUD_PyLong_From`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L15) · `macro` · L15
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l17-arnaud-pylong-as"></a>[`ARNAUD_PyLong_As`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L17) · `macro` · L17
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l18-arnaud-pylong-from"></a>[`ARNAUD_PyLong_From`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L18) · `macro` · L18
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l35-arpack-error"></a>[`ARPACK_ERROR`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L35) · `macro` · L35
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l43-pack-dict-to-state-s"></a>[`pack_dict_to_state_s`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L43) · `c` · L43
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l52-x"></a>[`X`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L52) · `macro` · L52
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l63-x"></a>[`X`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L63) · `macro` · L63
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l77-pack-dict-to-state-d"></a>[`pack_dict_to_state_d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L77) · `c` · L77
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l86-x"></a>[`X`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L86) · `macro` · L86
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l97-x"></a>[`X`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L97) · `macro` · L97
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l111-unpack-state-s-to-dict"></a>[`unpack_state_s_to_dict`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L111) · `c` · L111
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l120-x"></a>[`X`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L120) · `macro` · L120
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l134-x"></a>[`X`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L134) · `macro` · L134
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l151-unpack-state-d-to-dict"></a>[`unpack_state_d_to_dict`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L151) · `c` · L151
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l160-x"></a>[`X`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L160) · `macro` · L160
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l174-x"></a>[`X`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L174) · `macro` · L174
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l191-snaupd-wrap"></a>[`snaupd_wrap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L191) · `c` · L191
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l234-dnaupd-wrap"></a>[`dnaupd_wrap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L234) · `c` · L234
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l277-cnaupd-wrap"></a>[`cnaupd_wrap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L277) · `c` · L277
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l323-znaupd-wrap"></a>[`znaupd_wrap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L323) · `c` · L323
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l369-sneupd-wrap"></a>[`sneupd_wrap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L369) · `c` · L369
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l437-dneupd-wrap"></a>[`dneupd_wrap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L437) · `c` · L437
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l506-cneupd-wrap"></a>[`cneupd_wrap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L506) · `c` · L506
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l572-zneupd-wrap"></a>[`zneupd_wrap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L572) · `c` · L572
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l638-ssaupd-wrap"></a>[`ssaupd_wrap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L638) · `c` · L638
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l680-dsaupd-wrap"></a>[`dsaupd_wrap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L680) · `c` · L680
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l722-sseupd-wrap"></a>[`sseupd_wrap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L722) · `c` · L722
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l781-dseupd-wrap"></a>[`dseupd_wrap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L781) · `c` · L781
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-_arpackmodule-c-l1085-pyinit-arpacklib"></a>[`PyInit__arpacklib`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/_arpackmodule.c#L1085) · `c` · L1085

<a id="file-scipy-sparse-linalg-_eigen-arpack-arnaud-include-arnaud-arnaud-h"></a>

## [`scipy/sparse/linalg/_eigen/arpack/arnaud/include/arnaud/arnaud.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/include/arnaud/arnaud.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_eigen-arpack-arnaud-include-arnaud-types-h"></a>

## [`scipy/sparse/linalg/_eigen/arpack/arnaud/include/arnaud/types.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/include/arnaud/types.h)

- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-include-arnaud-types-h-l22-cmplx"></a>[`CMPLX`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/include/arnaud/types.h#L22) · `macro` · L22
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-include-arnaud-types-h-l25-cmplx"></a>[`CMPLX`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/include/arnaud/types.h#L25) · `macro` · L25
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-include-arnaud-types-h-l29-cmplx"></a>[`CMPLX`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/include/arnaud/types.h#L29) · `macro` · L29
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-include-arnaud-types-h-l36-cmplxf"></a>[`CMPLXF`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/include/arnaud/types.h#L36) · `macro` · L36
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-include-arnaud-types-h-l39-cmplxf"></a>[`CMPLXF`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/include/arnaud/types.h#L39) · `macro` · L39
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-include-arnaud-types-h-l43-cmplxf"></a>[`CMPLXF`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/include/arnaud/types.h#L43) · `macro` · L43
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-include-arnaud-types-h-l61-arnaud-cplxf"></a>[`ARNAUD_cplxf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/include/arnaud/types.h#L61) · `macro` · L61
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-include-arnaud-types-h-l62-arnaud-cplx"></a>[`ARNAUD_cplx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/include/arnaud/types.h#L62) · `macro` · L62
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-include-arnaud-types-h-l67-arnaud-cplxf"></a>[`ARNAUD_cplxf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/include/arnaud/types.h#L67) · `macro` · L67
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-include-arnaud-types-h-l68-arnaud-cplx"></a>[`ARNAUD_cplx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/include/arnaud/types.h#L68) · `macro` · L68

<a id="file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double-c"></a>

## [`scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double.c)

- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double-c-l34-arnaud-dneupd"></a>[`ARNAUD_dneupd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double.c#L34) · `c` · L34
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double-c-l509-arnaud-dnaupd"></a>[`ARNAUD_dnaupd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double.c#L509) · `c` · L509
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double-c-l608-dnaup2"></a>[`dnaup2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double.c#L608) · `c` · L608
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double-c-l1017-dnconv"></a>[`dnconv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double.c#L1017) · `c` · L1017
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double-c-l1036-dneigh"></a>[`dneigh`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double.c#L1036) · `c` · L1036
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double-c-l1150-dnaitr"></a>[`dnaitr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double.c#L1150) · `c` · L1150
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double-c-l1520-dnapps"></a>[`dnapps`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double.c#L1520) · `c` · L1520
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double-c-l1773-dngets"></a>[`dngets`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double.c#L1773) · `c` · L1773
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double-c-l1839-dgetv0"></a>[`dgetv0`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double.c#L1839) · `c` · L1839
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double-c-l2002-dsortc"></a>[`dsortc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double.c#L2002) · `c` · L2002
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double-c-l2065-sortc-lm"></a>[`sortc_LM`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double.c#L2065) · `c` · L2065
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double-c-l2071-sortc-sm"></a>[`sortc_SM`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double.c#L2071) · `c` · L2071
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double-c-l2077-sortc-lr"></a>[`sortc_LR`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double.c#L2077) · `c` · L2077
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double-c-l2084-sortc-sr"></a>[`sortc_SR`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double.c#L2084) · `c` · L2084
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double-c-l2091-sortc-li"></a>[`sortc_LI`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double.c#L2091) · `c` · L2091
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double-c-l2098-sortc-si"></a>[`sortc_SI`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double.c#L2098) · `c` · L2098

<a id="file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double-h"></a>

## [`scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double_complex-c"></a>

## [`scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double_complex.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double_complex.c)

- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double_complex-c-l34-arnaud-zneupd"></a>[`ARNAUD_zneupd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double_complex.c#L34) · `c` · L34
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double_complex-c-l440-arnaud-znaupd"></a>[`ARNAUD_znaupd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double_complex.c#L440) · `c` · L440
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double_complex-c-l543-znaup2"></a>[`znaup2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double_complex.c#L543) · `c` · L543
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double_complex-c-l937-znaitr"></a>[`znaitr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double_complex.c#L937) · `c` · L937
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double_complex-c-l1307-znapps"></a>[`znapps`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double_complex.c#L1307) · `c` · L1307
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double_complex-c-l1508-zneigh"></a>[`zneigh`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double_complex.c#L1508) · `c` · L1508
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double_complex-c-l1564-zngets"></a>[`zngets`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double_complex.c#L1564) · `c` · L1564
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double_complex-c-l1588-zgetv0"></a>[`zgetv0`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double_complex.c#L1588) · `c` · L1588
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double_complex-c-l1755-zsortc"></a>[`zsortc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double_complex.c#L1755) · `c` · L1755
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double_complex-c-l1814-sortc-lm"></a>[`sortc_LM`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double_complex.c#L1814) · `c` · L1814
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double_complex-c-l1815-sortc-sm"></a>[`sortc_SM`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double_complex.c#L1815) · `c` · L1815
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double_complex-c-l1816-sortc-lr"></a>[`sortc_LR`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double_complex.c#L1816) · `c` · L1816
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double_complex-c-l1817-sortc-sr"></a>[`sortc_SR`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double_complex.c#L1817) · `c` · L1817
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double_complex-c-l1818-sortc-li"></a>[`sortc_LI`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double_complex.c#L1818) · `c` · L1818
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double_complex-c-l1819-sortc-si"></a>[`sortc_SI`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double_complex.c#L1819) · `c` · L1819
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double_complex-c-l1825-arnaud-blas"></a>[`ARNAUD_BLAS`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double_complex.c#L1825) · `c` · L1825
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double_complex-c-l1826-scipy-zdotc-64"></a>[`scipy_zdotc_64_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double_complex.c#L1826) · `compiled` · L1826

<a id="file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_double_complex-h"></a>

## [`scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double_complex.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_double_complex.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single-c"></a>

## [`scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single.c)

- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single-c-l34-arnaud-sneupd"></a>[`ARNAUD_sneupd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single.c#L34) · `c` · L34
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single-c-l509-arnaud-snaupd"></a>[`ARNAUD_snaupd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single.c#L509) · `c` · L509
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single-c-l608-snaup2"></a>[`snaup2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single.c#L608) · `c` · L608
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single-c-l1017-snconv"></a>[`snconv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single.c#L1017) · `c` · L1017
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single-c-l1036-sneigh"></a>[`sneigh`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single.c#L1036) · `c` · L1036
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single-c-l1150-snaitr"></a>[`snaitr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single.c#L1150) · `c` · L1150
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single-c-l1520-snapps"></a>[`snapps`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single.c#L1520) · `c` · L1520
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single-c-l1773-sngets"></a>[`sngets`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single.c#L1773) · `c` · L1773
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single-c-l1839-sgetv0"></a>[`sgetv0`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single.c#L1839) · `c` · L1839
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single-c-l2002-ssortc"></a>[`ssortc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single.c#L2002) · `c` · L2002
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single-c-l2065-sortc-lm"></a>[`sortc_LM`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single.c#L2065) · `c` · L2065
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single-c-l2071-sortc-sm"></a>[`sortc_SM`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single.c#L2071) · `c` · L2071
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single-c-l2077-sortc-lr"></a>[`sortc_LR`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single.c#L2077) · `c` · L2077
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single-c-l2084-sortc-sr"></a>[`sortc_SR`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single.c#L2084) · `c` · L2084
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single-c-l2091-sortc-li"></a>[`sortc_LI`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single.c#L2091) · `c` · L2091
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single-c-l2098-sortc-si"></a>[`sortc_SI`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single.c#L2098) · `c` · L2098

<a id="file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single-h"></a>

## [`scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single_complex-c"></a>

## [`scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single_complex.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single_complex.c)

- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single_complex-c-l34-arnaud-cneupd"></a>[`ARNAUD_cneupd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single_complex.c#L34) · `c` · L34
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single_complex-c-l440-arnaud-cnaupd"></a>[`ARNAUD_cnaupd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single_complex.c#L440) · `c` · L440
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single_complex-c-l543-cnaup2"></a>[`cnaup2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single_complex.c#L543) · `c` · L543
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single_complex-c-l937-cnaitr"></a>[`cnaitr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single_complex.c#L937) · `c` · L937
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single_complex-c-l1307-cnapps"></a>[`cnapps`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single_complex.c#L1307) · `c` · L1307
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single_complex-c-l1508-cneigh"></a>[`cneigh`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single_complex.c#L1508) · `c` · L1508
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single_complex-c-l1564-cngets"></a>[`cngets`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single_complex.c#L1564) · `c` · L1564
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single_complex-c-l1588-cgetv0"></a>[`cgetv0`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single_complex.c#L1588) · `c` · L1588
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single_complex-c-l1755-csortc"></a>[`csortc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single_complex.c#L1755) · `c` · L1755
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single_complex-c-l1814-sortc-lm"></a>[`sortc_LM`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single_complex.c#L1814) · `c` · L1814
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single_complex-c-l1815-sortc-sm"></a>[`sortc_SM`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single_complex.c#L1815) · `c` · L1815
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single_complex-c-l1816-sortc-lr"></a>[`sortc_LR`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single_complex.c#L1816) · `c` · L1816
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single_complex-c-l1817-sortc-sr"></a>[`sortc_SR`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single_complex.c#L1817) · `c` · L1817
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single_complex-c-l1818-sortc-li"></a>[`sortc_LI`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single_complex.c#L1818) · `c` · L1818
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single_complex-c-l1819-sortc-si"></a>[`sortc_SI`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single_complex.c#L1819) · `c` · L1819
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single_complex-c-l1825-arnaud-blas"></a>[`ARNAUD_BLAS`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single_complex.c#L1825) · `c` · L1825
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single_complex-c-l1826-scipy-cdotc-64"></a>[`scipy_cdotc_64_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single_complex.c#L1826) · `compiled` · L1826

<a id="file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_n_single_complex-h"></a>

## [`scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single_complex.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_n_single_complex.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_double-c"></a>

## [`scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_double.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_double.c)

- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_double-c-l33-arnaud-dseupd"></a>[`ARNAUD_dseupd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_double.c#L33) · `c` · L33
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_double-c-l486-arnaud-dsaupd"></a>[`ARNAUD_dsaupd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_double.c#L486) · `c` · L486
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_double-c-l580-dsaup2"></a>[`dsaup2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_double.c#L580) · `c` · L580
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_double-c-l992-dsconv"></a>[`dsconv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_double.c#L992) · `c` · L992
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_double-c-l1010-dseigt"></a>[`dseigt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_double.c#L1010) · `c` · L1010
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_double-c-l1025-dsaitr"></a>[`dsaitr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_double.c#L1025) · `c` · L1025
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_double-c-l1413-dsapps"></a>[`dsapps`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_double.c#L1413) · `c` · L1413
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_double-c-l1593-dsgets"></a>[`dsgets`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_double.c#L1593) · `c` · L1593
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_double-c-l1642-dgetv0"></a>[`dgetv0`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_double.c#L1642) · `c` · L1642
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_double-c-l1805-dsortr"></a>[`dsortr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_double.c#L1805) · `c` · L1805
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_double-c-l1858-dsesrt"></a>[`dsesrt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_double.c#L1858) · `c` · L1858
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_double-c-l1909-dstqrb"></a>[`dstqrb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_double.c#L1909) · `c` · L1909
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_double-c-l2232-sortr-lm"></a>[`sortr_LM`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_double.c#L2232) · `c` · L2232
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_double-c-l2233-sortr-sm"></a>[`sortr_SM`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_double.c#L2233) · `c` · L2233
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_double-c-l2234-sortr-la"></a>[`sortr_LA`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_double.c#L2234) · `c` · L2234
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_double-c-l2235-sortr-sa"></a>[`sortr_SA`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_double.c#L2235) · `c` · L2235

<a id="file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_double-h"></a>

## [`scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_double.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_double.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_single-c"></a>

## [`scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_single.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_single.c)

- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_single-c-l33-arnaud-sseupd"></a>[`ARNAUD_sseupd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_single.c#L33) · `c` · L33
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_single-c-l486-arnaud-ssaupd"></a>[`ARNAUD_ssaupd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_single.c#L486) · `c` · L486
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_single-c-l580-ssaup2"></a>[`ssaup2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_single.c#L580) · `c` · L580
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_single-c-l992-ssconv"></a>[`ssconv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_single.c#L992) · `c` · L992
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_single-c-l1010-sseigt"></a>[`sseigt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_single.c#L1010) · `c` · L1010
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_single-c-l1025-ssaitr"></a>[`ssaitr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_single.c#L1025) · `c` · L1025
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_single-c-l1413-ssapps"></a>[`ssapps`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_single.c#L1413) · `c` · L1413
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_single-c-l1593-ssgets"></a>[`ssgets`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_single.c#L1593) · `c` · L1593
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_single-c-l1642-sgetv0"></a>[`sgetv0`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_single.c#L1642) · `c` · L1642
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_single-c-l1805-ssortr"></a>[`ssortr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_single.c#L1805) · `c` · L1805
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_single-c-l1858-ssesrt"></a>[`ssesrt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_single.c#L1858) · `c` · L1858
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_single-c-l1909-sstqrb"></a>[`sstqrb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_single.c#L1909) · `c` · L1909
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_single-c-l2232-sortr-lm"></a>[`sortr_LM`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_single.c#L2232) · `c` · L2232
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_single-c-l2233-sortr-sm"></a>[`sortr_SM`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_single.c#L2233) · `c` · L2233
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_single-c-l2234-sortr-la"></a>[`sortr_LA`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_single.c#L2234) · `c` · L2234
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_single-c-l2235-sortr-sa"></a>[`sortr_SA`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_single.c#L2235) · `c` · L2235

<a id="file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-arnaud_s_single-h"></a>

## [`scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_single.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/arnaud_s_single.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_eigen-arpack-arnaud-src-blaslapack_declarations-h"></a>

## [`scipy/sparse/linalg/_eigen/arpack/arnaud/src/blaslapack_declarations.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/blaslapack_declarations.h)

- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud-src-blaslapack_declarations-h-l22-arnaud-blas"></a>[`ARNAUD_BLAS`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud/src/blaslapack_declarations.h#L22) · `macro` · L22

<a id="file-scipy-sparse-linalg-_eigen-arpack-arnaud_blas_config-h"></a>

## [`scipy/sparse/linalg/_eigen/arpack/arnaud_blas_config.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud_blas_config.h)

- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arnaud_blas_config-h-l14-arnaud-blas"></a>[`ARNAUD_BLAS`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arnaud_blas_config.h#L14) · `macro` · L14

<a id="file-scipy-sparse-linalg-_eigen-arpack-arpack-py"></a>

## [`scipy/sparse/linalg/_eigen/arpack/arpack.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py)

- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l282-arpackerror"></a>[`ArpackError`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L282) · `class` · L282
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l294-arpackerror-init"></a>[`ArpackError.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L294) · `method` · L294
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l303-arpacknoconvergence"></a>[`ArpackNoConvergence`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L303) · `class` · L303
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l325-arpacknoconvergence-init"></a>[`ArpackNoConvergence.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L325) · `method` · L325
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l331-choose-ncv"></a>[`choose_ncv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L331) · `function` · L331
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l339-arpackparams"></a>[`_ArpackParams`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L339) · `class` · L339
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l340-arpackparams-init"></a>[`_ArpackParams.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L340) · `method` · L340
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l430-arpackparams-raise-no-convergence"></a>[`_ArpackParams._raise_no_convergence`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L430) · `method` · L430
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l446-symmetricarpackparams"></a>[`_SymmetricArpackParams`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L446) · `class` · L446
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l447-symmetricarpackparams-init"></a>[`_SymmetricArpackParams.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L447) · `method` · L447
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l510-symmetricarpackparams-init-self-b"></a>[`_SymmetricArpackParams.__init__.self.B`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L510) · `lambda` · L510
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l520-symmetricarpackparams-init-self-op"></a>[`_SymmetricArpackParams.__init__.self.OP`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L520) · `lambda` · L520
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l534-symmetricarpackparams-init-self-b"></a>[`_SymmetricArpackParams.__init__.self.B`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L534) · `lambda` · L534
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l537-symmetricarpackparams-init-self-op"></a>[`_SymmetricArpackParams.__init__.self.OP`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L537) · `lambda` · L537
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l549-symmetricarpackparams-init-self-op"></a>[`_SymmetricArpackParams.__init__.self.OP`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L549) · `lambda` · L549
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l562-symmetricarpackparams-init-self-op"></a>[`_SymmetricArpackParams.__init__.self.OP`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L562) · `lambda` · L562
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l563-symmetricarpackparams-init-self-b"></a>[`_SymmetricArpackParams.__init__.self.B`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L563) · `lambda` · L563
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l566-symmetricarpackparams-init-self-op"></a>[`_SymmetricArpackParams.__init__.self.OP`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L566) · `lambda` · L566
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l602-symmetricarpackparams-iterate"></a>[`_SymmetricArpackParams.iterate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L602) · `method` · L602
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l649-symmetricarpackparams-extract"></a>[`_SymmetricArpackParams.extract`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L649) · `method` · L649
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l677-unsymmetricarpackparams"></a>[`_UnsymmetricArpackParams`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L677) · `class` · L677
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l678-unsymmetricarpackparams-init"></a>[`_UnsymmetricArpackParams.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L678) · `method` · L678
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l724-unsymmetricarpackparams-init-self-b"></a>[`_UnsymmetricArpackParams.__init__.self.B`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L724) · `lambda` · L724
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l734-unsymmetricarpackparams-init-self-op"></a>[`_UnsymmetricArpackParams.__init__.self.OP`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L734) · `lambda` · L734
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l755-unsymmetricarpackparams-init-self-opa"></a>[`_UnsymmetricArpackParams.__init__.self.OPa`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L755) · `lambda` · L755
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l757-unsymmetricarpackparams-init-self-opa"></a>[`_UnsymmetricArpackParams.__init__.self.OPa`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L757) · `lambda` · L757
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l759-unsymmetricarpackparams-init-self-b"></a>[`_UnsymmetricArpackParams.__init__.self.B`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L759) · `lambda` · L759
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l765-unsymmetricarpackparams-init-self-op"></a>[`_UnsymmetricArpackParams.__init__.self.OP`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L765) · `lambda` · L765
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l801-unsymmetricarpackparams-iterate"></a>[`_UnsymmetricArpackParams.iterate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L801) · `method` · L801
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l855-unsymmetricarpackparams-extract"></a>[`_UnsymmetricArpackParams.extract`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L855) · `method` · L855
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l999-spluinv"></a>[`SpLuInv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L999) · `class` · L999
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l1006-spluinv-init"></a>[`SpLuInv.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L1006) · `method` · L1006
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l1011-spluinv-matvec"></a>[`SpLuInv._matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L1011) · `method` · L1011
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l1022-luinv"></a>[`LuInv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L1022) · `class` · L1022
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l1029-luinv-init"></a>[`LuInv.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L1029) · `method` · L1029
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l1033-luinv-matvec"></a>[`LuInv._matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L1033) · `method` · L1033
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l1037-gmres-loose"></a>[`gmres_loose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L1037) · `function` · L1037
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l1046-iterinv"></a>[`IterInv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L1046) · `class` · L1046
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l1053-iterinv-init"></a>[`IterInv.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L1053) · `method` · L1053
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l1069-iterinv-matvec"></a>[`IterInv._matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L1069) · `method` · L1069
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l1079-iteropinv"></a>[`IterOpInv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L1079) · `class` · L1079
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l1086-iteropinv-init"></a>[`IterOpInv.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L1086) · `method` · L1086
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l1091-iteropinv-init-mult-func"></a>[`IterOpInv.__init__.mult_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L1091) · `nested` · L1091
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l1094-iteropinv-init-mult-func-m-none"></a>[`IterOpInv.__init__.mult_func_M_None`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L1094) · `nested` · L1094
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l1117-iteropinv-matvec"></a>[`IterOpInv._matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L1117) · `method` · L1117
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l1127-fast-spmatrix-to-csc"></a>[`_fast_spmatrix_to_csc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L1127) · `function` · L1127
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l1139-get-inv-matvec"></a>[`get_inv_matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L1139) · `function` · L1139
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l1149-get-opinv-matvec"></a>[`get_OPinv_matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L1149) · `function` · L1149
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l1184-eigs"></a>[`eigs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L1184) · `function` · L1184
- [ ] <a id="scipy-sparse-linalg-_eigen-arpack-arpack-py-l1443-eigsh"></a>[`eigsh`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/arpack/arpack.py#L1443) · `function` · L1443

<a id="file-scipy-sparse-linalg-_eigen-lobpcg-__init__-py"></a>

## [`scipy/sparse/linalg/_eigen/lobpcg/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/lobpcg/__init__.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_eigen-lobpcg-lobpcg-py"></a>

## [`scipy/sparse/linalg/_eigen/lobpcg/lobpcg.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/lobpcg/lobpcg.py)

- [ ] <a id="scipy-sparse-linalg-_eigen-lobpcg-lobpcg-py-l30-report-nonhermitian"></a>[`_report_nonhermitian`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/lobpcg/lobpcg.py#L30) · `function` · L30
- [ ] <a id="scipy-sparse-linalg-_eigen-lobpcg-lobpcg-py-l47-as2d"></a>[`_as2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/lobpcg/lobpcg.py#L47) · `function` · L47
- [ ] <a id="scipy-sparse-linalg-_eigen-lobpcg-lobpcg-py-l59-makematmat"></a>[`_makeMatMat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/lobpcg/lobpcg.py#L59) · `function` · L59
- [ ] <a id="scipy-sparse-linalg-_eigen-lobpcg-lobpcg-py-l63-makematmat-lambda-16"></a>[`_makeMatMat.<lambda:16>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/lobpcg/lobpcg.py#L63) · `lambda` · L63
- [ ] <a id="scipy-sparse-linalg-_eigen-lobpcg-lobpcg-py-l65-makematmat-lambda-16"></a>[`_makeMatMat.<lambda:16>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/lobpcg/lobpcg.py#L65) · `lambda` · L65
- [ ] <a id="scipy-sparse-linalg-_eigen-lobpcg-lobpcg-py-l68-matmul-inplace"></a>[`_matmul_inplace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/lobpcg/lobpcg.py#L68) · `function` · L68
- [ ] <a id="scipy-sparse-linalg-_eigen-lobpcg-lobpcg-py-l96-applyconstraints"></a>[`_applyConstraints`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/lobpcg/lobpcg.py#L96) · `function` · L96
- [ ] <a id="scipy-sparse-linalg-_eigen-lobpcg-lobpcg-py-l103-b-orthonormalize"></a>[`_b_orthonormalize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/lobpcg/lobpcg.py#L103) · `function` · L103
- [ ] <a id="scipy-sparse-linalg-_eigen-lobpcg-lobpcg-py-l152-get-indx"></a>[`_get_indx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/lobpcg/lobpcg.py#L152) · `function` · L152
- [ ] <a id="scipy-sparse-linalg-_eigen-lobpcg-lobpcg-py-l163-handle-grama-gramb-verbosity"></a>[`_handle_gramA_gramB_verbosity`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/lobpcg/lobpcg.py#L163) · `function` · L163
- [ ] <a id="scipy-sparse-linalg-_eigen-lobpcg-lobpcg-py-l169-lobpcg"></a>[`lobpcg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_eigen/lobpcg/lobpcg.py#L169) · `function` · L169

<a id="file-scipy-sparse-linalg-_expm_multiply-py"></a>

## [`scipy/sparse/linalg/_expm_multiply.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_expm_multiply.py)

- [ ] <a id="scipy-sparse-linalg-_expm_multiply-py-l17-exact-inf-norm"></a>[`_exact_inf_norm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_expm_multiply.py#L17) · `function` · L17
- [ ] <a id="scipy-sparse-linalg-_expm_multiply-py-l27-exact-1-norm"></a>[`_exact_1_norm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_expm_multiply.py#L27) · `function` · L27
- [ ] <a id="scipy-sparse-linalg-_expm_multiply-py-l37-trace"></a>[`_trace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_expm_multiply.py#L37) · `function` · L37
- [ ] <a id="scipy-sparse-linalg-_expm_multiply-py-l45-traceest"></a>[`traceest`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_expm_multiply.py#L45) · `function` · L45
- [ ] <a id="scipy-sparse-linalg-_expm_multiply-py-l92-ident-like"></a>[`_ident_like`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_expm_multiply.py#L92) · `function` · L92
- [ ] <a id="scipy-sparse-linalg-_expm_multiply-py-l109-expm-multiply"></a>[`expm_multiply`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_expm_multiply.py#L109) · `function` · L109
- [ ] <a id="scipy-sparse-linalg-_expm_multiply-py-l214-expm-multiply-simple"></a>[`_expm_multiply_simple`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_expm_multiply.py#L214) · `function` · L214
- [ ] <a id="scipy-sparse-linalg-_expm_multiply-py-l280-expm-multiply-simple-core"></a>[`_expm_multiply_simple_core`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_expm_multiply.py#L280) · `function` · L280
- [ ] <a id="scipy-sparse-linalg-_expm_multiply-py-l353-onenormest-matrix-power"></a>[`_onenormest_matrix_power`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_expm_multiply.py#L353) · `function` · L353
- [ ] <a id="scipy-sparse-linalg-_expm_multiply-py-l396-lazyoperatornorminfo"></a>[`LazyOperatorNormInfo`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_expm_multiply.py#L396) · `class` · L396
- [ ] <a id="scipy-sparse-linalg-_expm_multiply-py-l408-lazyoperatornorminfo-init"></a>[`LazyOperatorNormInfo.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_expm_multiply.py#L408) · `method` · L408
- [ ] <a id="scipy-sparse-linalg-_expm_multiply-py-l430-lazyoperatornorminfo-set-scale"></a>[`LazyOperatorNormInfo.set_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_expm_multiply.py#L430) · `method` · L430
- [ ] <a id="scipy-sparse-linalg-_expm_multiply-py-l436-lazyoperatornorminfo-onenorm"></a>[`LazyOperatorNormInfo.onenorm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_expm_multiply.py#L436) · `method` · L436
- [ ] <a id="scipy-sparse-linalg-_expm_multiply-py-l444-lazyoperatornorminfo-d"></a>[`LazyOperatorNormInfo.d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_expm_multiply.py#L444) · `method` · L444
- [ ] <a id="scipy-sparse-linalg-_expm_multiply-py-l454-lazyoperatornorminfo-alpha"></a>[`LazyOperatorNormInfo.alpha`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_expm_multiply.py#L454) · `method` · L454
- [ ] <a id="scipy-sparse-linalg-_expm_multiply-py-l460-compute-cost-div-m"></a>[`_compute_cost_div_m`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_expm_multiply.py#L460) · `function` · L460
- [ ] <a id="scipy-sparse-linalg-_expm_multiply-py-l485-compute-p-max"></a>[`_compute_p_max`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_expm_multiply.py#L485) · `function` · L485
- [ ] <a id="scipy-sparse-linalg-_expm_multiply-py-l503-fragment-3-1"></a>[`_fragment_3_1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_expm_multiply.py#L503) · `function` · L503
- [ ] <a id="scipy-sparse-linalg-_expm_multiply-py-l561-condition-3-13"></a>[`_condition_3_13`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_expm_multiply.py#L561) · `function` · L561
- [ ] <a id="scipy-sparse-linalg-_expm_multiply-py-l597-expm-multiply-interval"></a>[`_expm_multiply_interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_expm_multiply.py#L597) · `function` · L597
- [ ] <a id="scipy-sparse-linalg-_expm_multiply-py-l735-expm-multiply-interval-core-0"></a>[`_expm_multiply_interval_core_0`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_expm_multiply.py#L735) · `function` · L735
- [ ] <a id="scipy-sparse-linalg-_expm_multiply-py-l754-expm-multiply-interval-core-1"></a>[`_expm_multiply_interval_core_1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_expm_multiply.py#L754) · `function` · L754
- [ ] <a id="scipy-sparse-linalg-_expm_multiply-py-l783-expm-multiply-interval-core-2"></a>[`_expm_multiply_interval_core_2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_expm_multiply.py#L783) · `function` · L783

<a id="file-scipy-sparse-linalg-_funm_multiply_krylov-py"></a>

## [`scipy/sparse/linalg/_funm_multiply_krylov.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_funm_multiply_krylov.py)

- [ ] <a id="scipy-sparse-linalg-_funm_multiply_krylov-py-l44-funm-multiply-krylov-arnoldi"></a>[`_funm_multiply_krylov_arnoldi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_funm_multiply_krylov.py#L44) · `function` · L44
- [ ] <a id="scipy-sparse-linalg-_funm_multiply_krylov-py-l95-funm-multiply-krylov-lanczos"></a>[`_funm_multiply_krylov_lanczos`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_funm_multiply_krylov.py#L95) · `function` · L95
- [ ] <a id="scipy-sparse-linalg-_funm_multiply_krylov-py-l149-funm-multiply-krylov"></a>[`funm_multiply_krylov`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_funm_multiply_krylov.py#L149) · `function` · L149

<a id="file-scipy-sparse-linalg-_interface-py"></a>

## [`scipy/sparse/linalg/_interface.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py)

- [ ] <a id="scipy-sparse-linalg-_interface-py-l72-linearoperator"></a>[`LinearOperator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L72) · `class` · L72
- [ ] <a id="scipy-sparse-linalg-_interface-py-l207-linearoperator-new"></a>[`LinearOperator.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L207) · `method` · L207
- [ ] <a id="scipy-sparse-linalg-_interface-py-l227-linearoperator-init"></a>[`LinearOperator.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L227) · `method` · L227
- [ ] <a id="scipy-sparse-linalg-_interface-py-l248-linearoperator-getstate"></a>[`LinearOperator.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L248) · `method` · L248
- [ ] <a id="scipy-sparse-linalg-_interface-py-l253-linearoperator-setstate"></a>[`LinearOperator.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L253) · `method` · L253
- [ ] <a id="scipy-sparse-linalg-_interface-py-l257-linearoperator-init-dtype"></a>[`LinearOperator._init_dtype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L257) · `method` · L257
- [ ] <a id="scipy-sparse-linalg-_interface-py-l278-linearoperator-matmat"></a>[`LinearOperator._matmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L278) · `method` · L278
- [ ] <a id="scipy-sparse-linalg-_interface-py-l298-linearoperator-matvec"></a>[`LinearOperator._matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L298) · `method` · L298
- [ ] <a id="scipy-sparse-linalg-_interface-py-l312-linearoperator-shared-matvec"></a>[`LinearOperator._shared_matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L312) · `method` · L312
- [ ] <a id="scipy-sparse-linalg-_interface-py-l363-linearoperator-matvec"></a>[`LinearOperator.matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L363) · `method` · L363
- [ ] <a id="scipy-sparse-linalg-_interface-py-l393-linearoperator-rmatvec"></a>[`LinearOperator.rmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L393) · `method` · L393
- [ ] <a id="scipy-sparse-linalg-_interface-py-l424-linearoperator-rmatvec"></a>[`LinearOperator._rmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L424) · `method` · L424
- [ ] <a id="scipy-sparse-linalg-_interface-py-l440-linearoperator-shared-matmat"></a>[`LinearOperator._shared_matmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L440) · `method` · L440
- [ ] <a id="scipy-sparse-linalg-_interface-py-l467-linearoperator-matmat"></a>[`LinearOperator.matmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L467) · `method` · L467
- [ ] <a id="scipy-sparse-linalg-_interface-py-l493-linearoperator-rmatmat"></a>[`LinearOperator.rmatmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L493) · `method` · L493
- [ ] <a id="scipy-sparse-linalg-_interface-py-l521-linearoperator-rmatmat"></a>[`LinearOperator._rmatmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L521) · `method` · L521
- [ ] <a id="scipy-sparse-linalg-_interface-py-l534-linearoperator-call"></a>[`LinearOperator.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L534) · `method` · L534
- [ ] <a id="scipy-sparse-linalg-_interface-py-l541-linearoperator-mul"></a>[`LinearOperator.__mul__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L541) · `method` · L541
- [ ] <a id="scipy-sparse-linalg-_interface-py-l548-linearoperator-truediv"></a>[`LinearOperator.__truediv__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L548) · `method` · L548
- [ ] <a id="scipy-sparse-linalg-_interface-py-l558-linearoperator-check-matching-namespace"></a>[`LinearOperator._check_matching_namespace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L558) · `method` · L558
- [ ] <a id="scipy-sparse-linalg-_interface-py-l569-linearoperator-dot"></a>[`LinearOperator.dot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L569) · `method` · L569
- [ ] <a id="scipy-sparse-linalg-_interface-py-l647-linearoperator-matmul"></a>[`LinearOperator.__matmul__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L647) · `method` · L647
- [ ] <a id="scipy-sparse-linalg-_interface-py-l658-linearoperator-rmatmul"></a>[`LinearOperator.__rmatmul__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L658) · `method` · L658
- [ ] <a id="scipy-sparse-linalg-_interface-py-l669-linearoperator-rmul"></a>[`LinearOperator.__rmul__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L669) · `method` · L669
- [ ] <a id="scipy-sparse-linalg-_interface-py-l676-linearoperator-rdot"></a>[`LinearOperator.rdot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L676) · `method` · L676
- [ ] <a id="scipy-sparse-linalg-_interface-py-l749-linearoperator-rdot-mt"></a>[`LinearOperator.rdot.mT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L749) · `nested` · L749
- [ ] <a id="scipy-sparse-linalg-_interface-py-l762-linearoperator-pow"></a>[`LinearOperator.__pow__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L762) · `method` · L762
- [ ] <a id="scipy-sparse-linalg-_interface-py-l769-linearoperator-add"></a>[`LinearOperator.__add__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L769) · `method` · L769
- [ ] <a id="scipy-sparse-linalg-_interface-py-l781-linearoperator-neg"></a>[`LinearOperator.__neg__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L781) · `method` · L781
- [ ] <a id="scipy-sparse-linalg-_interface-py-l784-linearoperator-sub"></a>[`LinearOperator.__sub__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L784) · `method` · L784
- [ ] <a id="scipy-sparse-linalg-_interface-py-l787-linearoperator-repr"></a>[`LinearOperator.__repr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L787) · `method` · L787
- [ ] <a id="scipy-sparse-linalg-_interface-py-l796-linearoperator-adjoint"></a>[`LinearOperator.adjoint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L796) · `method` · L796
- [ ] <a id="scipy-sparse-linalg-_interface-py-l816-linearoperator-h"></a>[`LinearOperator.H`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L816) · `method` · L816
- [ ] <a id="scipy-sparse-linalg-_interface-py-l825-linearoperator-transpose"></a>[`LinearOperator.transpose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L825) · `method` · L825
- [ ] <a id="scipy-sparse-linalg-_interface-py-l840-linearoperator-t"></a>[`LinearOperator.T`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L840) · `method` · L840
- [ ] <a id="scipy-sparse-linalg-_interface-py-l849-linearoperator-adjoint"></a>[`LinearOperator._adjoint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L849) · `method` · L849
- [ ] <a id="scipy-sparse-linalg-_interface-py-l854-linearoperator-transpose"></a>[`LinearOperator._transpose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L854) · `method` · L854
- [ ] <a id="scipy-sparse-linalg-_interface-py-l860-customlinearoperator"></a>[`_CustomLinearOperator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L860) · `class` · L860
- [ ] <a id="scipy-sparse-linalg-_interface-py-l863-customlinearoperator-init"></a>[`_CustomLinearOperator.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L863) · `method` · L863
- [ ] <a id="scipy-sparse-linalg-_interface-py-l884-customlinearoperator-matmat"></a>[`_CustomLinearOperator._matmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L884) · `method` · L884
- [ ] <a id="scipy-sparse-linalg-_interface-py-l890-customlinearoperator-matvec"></a>[`_CustomLinearOperator._matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L890) · `method` · L890
- [ ] <a id="scipy-sparse-linalg-_interface-py-l893-customlinearoperator-rmatvec"></a>[`_CustomLinearOperator._rmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L893) · `method` · L893
- [ ] <a id="scipy-sparse-linalg-_interface-py-l899-customlinearoperator-rmatmat"></a>[`_CustomLinearOperator._rmatmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L899) · `method` · L899
- [ ] <a id="scipy-sparse-linalg-_interface-py-l905-customlinearoperator-adjoint"></a>[`_CustomLinearOperator._adjoint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L905) · `method` · L905
- [ ] <a id="scipy-sparse-linalg-_interface-py-l917-adjointlinearoperator"></a>[`_AdjointLinearOperator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L917) · `class` · L917
- [ ] <a id="scipy-sparse-linalg-_interface-py-l920-adjointlinearoperator-init"></a>[`_AdjointLinearOperator.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L920) · `method` · L920
- [ ] <a id="scipy-sparse-linalg-_interface-py-l926-adjointlinearoperator-matvec"></a>[`_AdjointLinearOperator._matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L926) · `method` · L926
- [ ] <a id="scipy-sparse-linalg-_interface-py-l929-adjointlinearoperator-rmatvec"></a>[`_AdjointLinearOperator._rmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L929) · `method` · L929
- [ ] <a id="scipy-sparse-linalg-_interface-py-l932-adjointlinearoperator-matmat"></a>[`_AdjointLinearOperator._matmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L932) · `method` · L932
- [ ] <a id="scipy-sparse-linalg-_interface-py-l935-adjointlinearoperator-rmatmat"></a>[`_AdjointLinearOperator._rmatmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L935) · `method` · L935
- [ ] <a id="scipy-sparse-linalg-_interface-py-l939-transposedlinearoperator"></a>[`_TransposedLinearOperator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L939) · `class` · L939
- [ ] <a id="scipy-sparse-linalg-_interface-py-l942-transposedlinearoperator-init"></a>[`_TransposedLinearOperator.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L942) · `method` · L942
- [ ] <a id="scipy-sparse-linalg-_interface-py-l948-transposedlinearoperator-matvec"></a>[`_TransposedLinearOperator._matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L948) · `method` · L948
- [ ] <a id="scipy-sparse-linalg-_interface-py-l951-transposedlinearoperator-rmatvec"></a>[`_TransposedLinearOperator._rmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L951) · `method` · L951
- [ ] <a id="scipy-sparse-linalg-_interface-py-l954-transposedlinearoperator-matmat"></a>[`_TransposedLinearOperator._matmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L954) · `method` · L954
- [ ] <a id="scipy-sparse-linalg-_interface-py-l957-transposedlinearoperator-rmatmat"></a>[`_TransposedLinearOperator._rmatmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L957) · `method` · L957
- [ ] <a id="scipy-sparse-linalg-_interface-py-l961-get-dtype"></a>[`_get_dtype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L961) · `function` · L961
- [ ] <a id="scipy-sparse-linalg-_interface-py-l972-sumlinearoperator"></a>[`_SumLinearOperator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L972) · `class` · L972
- [ ] <a id="scipy-sparse-linalg-_interface-py-l975-sumlinearoperator-init"></a>[`_SumLinearOperator.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L975) · `method` · L975
- [ ] <a id="scipy-sparse-linalg-_interface-py-l986-sumlinearoperator-matvec"></a>[`_SumLinearOperator._matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L986) · `method` · L986
- [ ] <a id="scipy-sparse-linalg-_interface-py-l989-sumlinearoperator-rmatvec"></a>[`_SumLinearOperator._rmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L989) · `method` · L989
- [ ] <a id="scipy-sparse-linalg-_interface-py-l992-sumlinearoperator-rmatmat"></a>[`_SumLinearOperator._rmatmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L992) · `method` · L992
- [ ] <a id="scipy-sparse-linalg-_interface-py-l995-sumlinearoperator-matmat"></a>[`_SumLinearOperator._matmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L995) · `method` · L995
- [ ] <a id="scipy-sparse-linalg-_interface-py-l998-sumlinearoperator-adjoint"></a>[`_SumLinearOperator._adjoint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L998) · `method` · L998
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1003-productlinearoperator"></a>[`_ProductLinearOperator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1003) · `class` · L1003
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1006-productlinearoperator-init"></a>[`_ProductLinearOperator.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1006) · `method` · L1006
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1017-productlinearoperator-matvec"></a>[`_ProductLinearOperator._matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1017) · `method` · L1017
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1020-productlinearoperator-rmatvec"></a>[`_ProductLinearOperator._rmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1020) · `method` · L1020
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1023-productlinearoperator-rmatmat"></a>[`_ProductLinearOperator._rmatmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1023) · `method` · L1023
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1026-productlinearoperator-matmat"></a>[`_ProductLinearOperator._matmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1026) · `method` · L1026
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1029-productlinearoperator-adjoint"></a>[`_ProductLinearOperator._adjoint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1029) · `method` · L1029
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1034-scaledlinearoperator"></a>[`_ScaledLinearOperator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1034) · `class` · L1034
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1037-scaledlinearoperator-init"></a>[`_ScaledLinearOperator.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1037) · `method` · L1037
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1053-scaledlinearoperator-matvec"></a>[`_ScaledLinearOperator._matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1053) · `method` · L1053
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1056-scaledlinearoperator-rmatvec"></a>[`_ScaledLinearOperator._rmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1056) · `method` · L1056
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1059-scaledlinearoperator-rmatmat"></a>[`_ScaledLinearOperator._rmatmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1059) · `method` · L1059
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1062-scaledlinearoperator-matmat"></a>[`_ScaledLinearOperator._matmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1062) · `method` · L1062
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1065-scaledlinearoperator-adjoint"></a>[`_ScaledLinearOperator._adjoint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1065) · `method` · L1065
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1070-powerlinearoperator"></a>[`_PowerLinearOperator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1070) · `class` · L1070
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1073-powerlinearoperator-init"></a>[`_PowerLinearOperator.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1073) · `method` · L1073
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1085-powerlinearoperator-power"></a>[`_PowerLinearOperator._power`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1085) · `method` · L1085
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1091-powerlinearoperator-matvec"></a>[`_PowerLinearOperator._matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1091) · `method` · L1091
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1094-powerlinearoperator-rmatvec"></a>[`_PowerLinearOperator._rmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1094) · `method` · L1094
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1097-powerlinearoperator-rmatmat"></a>[`_PowerLinearOperator._rmatmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1097) · `method` · L1097
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1100-powerlinearoperator-matmat"></a>[`_PowerLinearOperator._matmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1100) · `method` · L1100
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1103-powerlinearoperator-adjoint"></a>[`_PowerLinearOperator._adjoint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1103) · `method` · L1103
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1108-matrixlinearoperator"></a>[`MatrixLinearOperator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1108) · `class` · L1108
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1111-matrixlinearoperator-init"></a>[`MatrixLinearOperator.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1111) · `method` · L1111
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1117-matrixlinearoperator-matmat"></a>[`MatrixLinearOperator._matmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1117) · `method` · L1117
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1120-matrixlinearoperator-adjoint"></a>[`MatrixLinearOperator._adjoint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1120) · `method` · L1120
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1126-adjointmatrixoperator"></a>[`_AdjointMatrixOperator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1126) · `class` · L1126
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1129-adjointmatrixoperator-init"></a>[`_AdjointMatrixOperator.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1129) · `method` · L1129
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1141-adjointmatrixoperator-adjoint"></a>[`_AdjointMatrixOperator._adjoint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1141) · `method` · L1141
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1145-identityoperator"></a>[`IdentityOperator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1145) · `class` · L1145
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1146-identityoperator-init"></a>[`IdentityOperator.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1146) · `method` · L1146
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1149-identityoperator-matvec"></a>[`IdentityOperator._matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1149) · `method` · L1149
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1152-identityoperator-rmatvec"></a>[`IdentityOperator._rmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1152) · `method` · L1152
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1155-identityoperator-rmatmat"></a>[`IdentityOperator._rmatmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1155) · `method` · L1155
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1158-identityoperator-matmat"></a>[`IdentityOperator._matmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1158) · `method` · L1158
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1161-identityoperator-adjoint"></a>[`IdentityOperator._adjoint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1161) · `method` · L1161
- [ ] <a id="scipy-sparse-linalg-_interface-py-l1166-aslinearoperator"></a>[`aslinearoperator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1166) · `function` · L1166

<a id="file-scipy-sparse-linalg-_isolve-__init__-py"></a>

## [`scipy/sparse/linalg/_isolve/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/__init__.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_isolve-_gcrotmk-py"></a>

## [`scipy/sparse/linalg/_isolve/_gcrotmk.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/_gcrotmk.py)

- [ ] <a id="scipy-sparse-linalg-_isolve-_gcrotmk-py-l16-fgmres"></a>[`_fgmres`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/_gcrotmk.py#L16) · `function` · L16
- [ ] <a id="scipy-sparse-linalg-_isolve-_gcrotmk-py-l66-fgmres-lpsolve"></a>[`_fgmres.lpsolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/_gcrotmk.py#L66) · `nested` · L66
- [ ] <a id="scipy-sparse-linalg-_isolve-_gcrotmk-py-l69-fgmres-rpsolve"></a>[`_fgmres.rpsolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/_gcrotmk.py#L69) · `nested` · L69
- [ ] <a id="scipy-sparse-linalg-_isolve-_gcrotmk-py-l187-gcrotmk"></a>[`gcrotmk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/_gcrotmk.py#L187) · `function` · L187
- [ ] <a id="scipy-sparse-linalg-_isolve-_gcrotmk-py-l320-gcrotmk-key-lambda"></a>[`gcrotmk.key=<lambda>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/_gcrotmk.py#L320) · `lambda` · L320

<a id="file-scipy-sparse-linalg-_isolve-iterative-py"></a>

## [`scipy/sparse/linalg/_isolve/iterative.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/iterative.py)

- [ ] <a id="scipy-sparse-linalg-_isolve-iterative-py-l11-get-atol-rtol"></a>[`_get_atol_rtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/iterative.py#L11) · `function` · L11
- [ ] <a id="scipy-sparse-linalg-_isolve-iterative-py-l26-bicg"></a>[`bicg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/iterative.py#L26) · `function` · L26
- [ ] <a id="scipy-sparse-linalg-_isolve-iterative-py-l161-bicgstab"></a>[`bicgstab`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/iterative.py#L161) · `function` · L161
- [ ] <a id="scipy-sparse-linalg-_isolve-iterative-py-l311-cg"></a>[`cg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/iterative.py#L311) · `function` · L311
- [ ] <a id="scipy-sparse-linalg-_isolve-iterative-py-l434-cgs"></a>[`cgs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/iterative.py#L434) · `function` · L434
- [ ] <a id="scipy-sparse-linalg-_isolve-iterative-py-l593-gmres"></a>[`gmres`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/iterative.py#L593) · `function` · L593
- [ ] <a id="scipy-sparse-linalg-_isolve-iterative-py-l856-qmr"></a>[`qmr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/iterative.py#L856) · `function` · L856
- [ ] <a id="scipy-sparse-linalg-_isolve-iterative-py-l927-qmr-left-psolve"></a>[`qmr.left_psolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/iterative.py#L927) · `nested` · L927
- [ ] <a id="scipy-sparse-linalg-_isolve-iterative-py-l930-qmr-right-psolve"></a>[`qmr.right_psolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/iterative.py#L930) · `nested` · L930
- [ ] <a id="scipy-sparse-linalg-_isolve-iterative-py-l933-qmr-left-rpsolve"></a>[`qmr.left_rpsolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/iterative.py#L933) · `nested` · L933
- [ ] <a id="scipy-sparse-linalg-_isolve-iterative-py-l936-qmr-right-rpsolve"></a>[`qmr.right_rpsolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/iterative.py#L936) · `nested` · L936
- [ ] <a id="scipy-sparse-linalg-_isolve-iterative-py-l945-qmr-id"></a>[`qmr.id`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/iterative.py#L945) · `nested` · L945

<a id="file-scipy-sparse-linalg-_isolve-lgmres-py"></a>

## [`scipy/sparse/linalg/_isolve/lgmres.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/lgmres.py)

- [ ] <a id="scipy-sparse-linalg-_isolve-lgmres-py-l17-lgmres"></a>[`lgmres`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/lgmres.py#L17) · `function` · L17

<a id="file-scipy-sparse-linalg-_isolve-lsmr-py"></a>

## [`scipy/sparse/linalg/_isolve/lsmr.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/lsmr.py)

- [ ] <a id="scipy-sparse-linalg-_isolve-lsmr-py-l29-lsmr"></a>[`lsmr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/lsmr.py#L29) · `function` · L29

<a id="file-scipy-sparse-linalg-_isolve-lsqr-py"></a>

## [`scipy/sparse/linalg/_isolve/lsqr.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/lsqr.py)

- [ ] <a id="scipy-sparse-linalg-_isolve-lsqr-py-l62-sym-ortho"></a>[`_sym_ortho`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/lsqr.py#L62) · `function` · L62
- [ ] <a id="scipy-sparse-linalg-_isolve-lsqr-py-l97-lsqr"></a>[`lsqr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/lsqr.py#L97) · `function` · L97

<a id="file-scipy-sparse-linalg-_isolve-minres-py"></a>

## [`scipy/sparse/linalg/_isolve/minres.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/minres.py)

- [ ] <a id="scipy-sparse-linalg-_isolve-minres-py-l13-minres"></a>[`minres`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/minres.py#L13) · `function` · L13

<a id="file-scipy-sparse-linalg-_isolve-tfqmr-py"></a>

## [`scipy/sparse/linalg/_isolve/tfqmr.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/tfqmr.py)

- [ ] <a id="scipy-sparse-linalg-_isolve-tfqmr-py-l12-tfqmr"></a>[`tfqmr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/tfqmr.py#L12) · `function` · L12

<a id="file-scipy-sparse-linalg-_isolve-utils-py"></a>

## [`scipy/sparse/linalg/_isolve/utils.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/utils.py)

- [ ] <a id="scipy-sparse-linalg-_isolve-utils-py-l19-coerce"></a>[`coerce`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/utils.py#L19) · `function` · L19
- [ ] <a id="scipy-sparse-linalg-_isolve-utils-py-l27-id"></a>[`id`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/utils.py#L27) · `function` · L27
- [ ] <a id="scipy-sparse-linalg-_isolve-utils-py-l31-make-system"></a>[`make_system`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/utils.py#L31) · `function` · L31

<a id="file-scipy-sparse-linalg-_matfuncs-py"></a>

## [`scipy/sparse/linalg/_matfuncs.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py)

- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l31-inv"></a>[`inv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L31) · `function` · L31
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l80-onenorm-matrix-power-nnm"></a>[`_onenorm_matrix_power_nnm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L80) · `function` · L80
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l113-is-upper-triangular"></a>[`_is_upper_triangular`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L113) · `function` · L113
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l128-smart-matrix-product"></a>[`_smart_matrix_product`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L128) · `function` · L128
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l171-matrixpoweroperator"></a>[`MatrixPowerOperator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L171) · `class` · L171
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l173-matrixpoweroperator-init"></a>[`MatrixPowerOperator.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L173) · `method` · L173
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l183-matrixpoweroperator-matvec"></a>[`MatrixPowerOperator._matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L183) · `method` · L183
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l188-matrixpoweroperator-rmatvec"></a>[`MatrixPowerOperator._rmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L188) · `method` · L188
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l195-matrixpoweroperator-matmat"></a>[`MatrixPowerOperator._matmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L195) · `method` · L195
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l201-matrixpoweroperator-t"></a>[`MatrixPowerOperator.T`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L201) · `method` · L201
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l205-productoperator"></a>[`ProductOperator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L205) · `class` · L205
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l210-productoperator-init"></a>[`ProductOperator.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L210) · `method` · L210
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l231-productoperator-matvec"></a>[`ProductOperator._matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L231) · `method` · L231
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l236-productoperator-rmatvec"></a>[`ProductOperator._rmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L236) · `method` · L236
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l242-productoperator-matmat"></a>[`ProductOperator._matmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L242) · `method` · L242
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l248-productoperator-t"></a>[`ProductOperator.T`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L248) · `method` · L248
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l253-onenormest-matrix-power"></a>[`_onenormest_matrix_power`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L253) · `function` · L253
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l294-onenormest-product"></a>[`_onenormest_product`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L294) · `function` · L294
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l336-expmpadehelper"></a>[`_ExpmPadeHelper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L336) · `class` · L336
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l346-expmpadehelper-init"></a>[`_ExpmPadeHelper.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L346) · `method` · L346
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l381-expmpadehelper-a2"></a>[`_ExpmPadeHelper.A2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L381) · `method` · L381
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l388-expmpadehelper-a4"></a>[`_ExpmPadeHelper.A4`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L388) · `method` · L388
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l395-expmpadehelper-a6"></a>[`_ExpmPadeHelper.A6`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L395) · `method` · L395
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l402-expmpadehelper-a8"></a>[`_ExpmPadeHelper.A8`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L402) · `method` · L402
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l409-expmpadehelper-a10"></a>[`_ExpmPadeHelper.A10`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L409) · `method` · L409
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l416-expmpadehelper-d4-tight"></a>[`_ExpmPadeHelper.d4_tight`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L416) · `method` · L416
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l422-expmpadehelper-d6-tight"></a>[`_ExpmPadeHelper.d6_tight`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L422) · `method` · L422
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l428-expmpadehelper-d8-tight"></a>[`_ExpmPadeHelper.d8_tight`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L428) · `method` · L428
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l434-expmpadehelper-d10-tight"></a>[`_ExpmPadeHelper.d10_tight`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L434) · `method` · L434
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l440-expmpadehelper-d4-loose"></a>[`_ExpmPadeHelper.d4_loose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L440) · `method` · L440
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l452-expmpadehelper-d6-loose"></a>[`_ExpmPadeHelper.d6_loose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L452) · `method` · L452
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l464-expmpadehelper-d8-loose"></a>[`_ExpmPadeHelper.d8_loose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L464) · `method` · L464
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l476-expmpadehelper-d10-loose"></a>[`_ExpmPadeHelper.d10_loose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L476) · `method` · L476
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l487-expmpadehelper-pade3"></a>[`_ExpmPadeHelper.pade3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L487) · `method` · L487
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l495-expmpadehelper-pade5"></a>[`_ExpmPadeHelper.pade5`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L495) · `method` · L495
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l503-expmpadehelper-pade7"></a>[`_ExpmPadeHelper.pade7`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L503) · `method` · L503
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l511-expmpadehelper-pade9"></a>[`_ExpmPadeHelper.pade9`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L511) · `method` · L511
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l522-expmpadehelper-pade13-scaled"></a>[`_ExpmPadeHelper.pade13_scaled`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L522) · `method` · L522
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l545-expm"></a>[`expm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L545) · `function` · L545
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l593-expm"></a>[`_expm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L593) · `function` · L593
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l683-solve-p-q"></a>[`_solve_P_Q`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L683) · `function` · L683
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l715-exp-sinch"></a>[`_exp_sinch`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L715) · `function` · L715
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l746-eq-10-42"></a>[`_eq_10_42`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L746) · `function` · L746
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l770-fragment-2-1"></a>[`_fragment_2_1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L770) · `function` · L770
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l819-ell"></a>[`_ell`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L819) · `function` · L819
- [ ] <a id="scipy-sparse-linalg-_matfuncs-py-l865-matrix-power"></a>[`matrix_power`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_matfuncs.py#L865) · `function` · L865

<a id="file-scipy-sparse-linalg-_norm-py"></a>

## [`scipy/sparse/linalg/_norm.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_norm.py)

- [ ] <a id="scipy-sparse-linalg-_norm-py-l15-sparse-frobenius-norm"></a>[`_sparse_frobenius_norm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_norm.py#L15) · `function` · L15
- [ ] <a id="scipy-sparse-linalg-_norm-py-l20-norm"></a>[`norm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_norm.py#L20) · `function` · L20
- [ ] <a id="scipy-sparse-linalg-_norm-py-l195-ravel"></a>[`_ravel`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_norm.py#L195) · `function` · L195

<a id="file-scipy-sparse-linalg-_onenormest-py"></a>

## [`scipy/sparse/linalg/_onenormest.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_onenormest.py)

- [ ] <a id="scipy-sparse-linalg-_onenormest-py-l11-onenormest"></a>[`onenormest`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_onenormest.py#L11) · `function` · L11
- [ ] <a id="scipy-sparse-linalg-_onenormest-py-l121-blocked-elementwise"></a>[`_blocked_elementwise`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_onenormest.py#L121) · `function` · L121
- [ ] <a id="scipy-sparse-linalg-_onenormest-py-l128-blocked-elementwise-wrapper"></a>[`_blocked_elementwise.wrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_onenormest.py#L128) · `nested` · L128
- [ ] <a id="scipy-sparse-linalg-_onenormest-py-l143-sign-round-up"></a>[`sign_round_up`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_onenormest.py#L143) · `function` · L143
- [ ] <a id="scipy-sparse-linalg-_onenormest-py-l160-max-abs-axis1"></a>[`_max_abs_axis1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_onenormest.py#L160) · `function` · L160
- [ ] <a id="scipy-sparse-linalg-_onenormest-py-l164-sum-abs-axis0"></a>[`_sum_abs_axis0`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_onenormest.py#L164) · `function` · L164
- [ ] <a id="scipy-sparse-linalg-_onenormest-py-l176-elementary-vector"></a>[`elementary_vector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_onenormest.py#L176) · `function` · L176
- [ ] <a id="scipy-sparse-linalg-_onenormest-py-l182-vectors-are-parallel"></a>[`vectors_are_parallel`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_onenormest.py#L182) · `function` · L182
- [ ] <a id="scipy-sparse-linalg-_onenormest-py-l192-every-col-of-x-is-parallel-to-a-col-of-y"></a>[`every_col_of_X_is_parallel_to_a_col_of_Y`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_onenormest.py#L192) · `function` · L192
- [ ] <a id="scipy-sparse-linalg-_onenormest-py-l199-column-needs-resampling"></a>[`column_needs_resampling`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_onenormest.py#L199) · `function` · L199
- [ ] <a id="scipy-sparse-linalg-_onenormest-py-l213-resample-column"></a>[`resample_column`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_onenormest.py#L213) · `function` · L213
- [ ] <a id="scipy-sparse-linalg-_onenormest-py-l217-less-than-or-close"></a>[`less_than_or_close`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_onenormest.py#L217) · `function` · L217
- [ ] <a id="scipy-sparse-linalg-_onenormest-py-l221-onenormest-core"></a>[`_onenormest_core`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_onenormest.py#L221) · `function` · L221

<a id="file-scipy-sparse-linalg-_propack-propack-include-propack-propack-h"></a>

## [`scipy/sparse/linalg/_propack/PROPACK/include/propack/propack.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/include/propack/propack.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_propack-propack-include-propack-types-h"></a>

## [`scipy/sparse/linalg/_propack/PROPACK/include/propack/types.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/include/propack/types.h)

- [ ] <a id="scipy-sparse-linalg-_propack-propack-include-propack-types-h-l13-propack-cplxf"></a>[`PROPACK_cplxf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/include/propack/types.h#L13) · `macro` · L13
- [ ] <a id="scipy-sparse-linalg-_propack-propack-include-propack-types-h-l14-propack-cplx"></a>[`PROPACK_cplx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/include/propack/types.h#L14) · `macro` · L14
- [ ] <a id="scipy-sparse-linalg-_propack-propack-include-propack-types-h-l19-propack-cplxf"></a>[`PROPACK_cplxf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/include/propack/types.h#L19) · `macro` · L19
- [ ] <a id="scipy-sparse-linalg-_propack-propack-include-propack-types-h-l20-propack-cplx"></a>[`PROPACK_cplx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/include/propack/types.h#L20) · `macro` · L20

<a id="file-scipy-sparse-linalg-_propack-propack-src-common-c"></a>

## [`scipy/sparse/linalg/_propack/PROPACK/src/common.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/common.c)

- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-common-c-l10-rol64"></a>[`rol64`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/common.c#L10) · `c` · L10
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-common-c-l14-xoshiro256p"></a>[`xoshiro256p`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/common.c#L14) · `c` · L14
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-common-c-l29-random-double"></a>[`random_double`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/common.c#L29) · `c` · L29
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-common-c-l41-random-float"></a>[`random_float`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/common.c#L41) · `c` · L41
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-common-c-l57-sbsvdstep"></a>[`sbsvdstep`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/common.c#L57) · `c` · L57
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-common-c-l115-sbdqr"></a>[`sbdqr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/common.c#L115) · `c` · L115
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-common-c-l169-srefinebounds"></a>[`srefinebounds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/common.c#L169) · `c` · L169
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-common-c-l218-scompute-int"></a>[`scompute_int`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/common.c#L218) · `c` · L218
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-common-c-l283-sset-mu"></a>[`sset_mu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/common.c#L283) · `c` · L283
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-common-c-l297-supdate-mu"></a>[`supdate_mu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/common.c#L297) · `c` · L297
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-common-c-l330-supdate-nu"></a>[`supdate_nu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/common.c#L330) · `c` · L330
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-common-c-l351-dbsvdstep"></a>[`dbsvdstep`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/common.c#L351) · `c` · L351
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-common-c-l409-dbdqr"></a>[`dbdqr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/common.c#L409) · `c` · L409
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-common-c-l463-drefinebounds"></a>[`drefinebounds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/common.c#L463) · `c` · L463
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-common-c-l512-dcompute-int"></a>[`dcompute_int`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/common.c#L512) · `c` · L512
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-common-c-l577-dset-mu"></a>[`dset_mu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/common.c#L577) · `c` · L577
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-common-c-l591-dupdate-mu"></a>[`dupdate_mu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/common.c#L591) · `c` · L591
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-common-c-l622-dupdate-nu"></a>[`dupdate_nu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/common.c#L622) · `c` · L622

<a id="file-scipy-sparse-linalg-_propack-propack-src-gemm_overwrite-c"></a>

## [`scipy/sparse/linalg/_propack/PROPACK/src/gemm_overwrite.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/gemm_overwrite.c)

- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-gemm_overwrite-c-l4-sgemm-ovwr"></a>[`sgemm_ovwr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/gemm_overwrite.c#L4) · `c` · L4
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-gemm_overwrite-c-l80-sgemm-ovwr-left"></a>[`sgemm_ovwr_left`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/gemm_overwrite.c#L80) · `c` · L80
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-gemm_overwrite-c-l136-dgemm-ovwr"></a>[`dgemm_ovwr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/gemm_overwrite.c#L136) · `c` · L136
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-gemm_overwrite-c-l211-dgemm-ovwr-left"></a>[`dgemm_ovwr_left`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/gemm_overwrite.c#L211) · `c` · L211
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-gemm_overwrite-c-l283-csgemm-kernel"></a>[`csgemm_kernel`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/gemm_overwrite.c#L283) · `c` · L283
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-gemm_overwrite-c-l318-csgemm-ovwr-left"></a>[`csgemm_ovwr_left`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/gemm_overwrite.c#L318) · `c` · L318
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-gemm_overwrite-c-l378-zdgemm-kernel"></a>[`zdgemm_kernel`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/gemm_overwrite.c#L378) · `c` · L378
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-gemm_overwrite-c-l413-zdgemm-ovwr-left"></a>[`zdgemm_ovwr_left`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/gemm_overwrite.c#L413) · `c` · L413

<a id="file-scipy-sparse-linalg-_propack-propack-src-getu0-c"></a>

## [`scipy/sparse/linalg/_propack/PROPACK/src/getu0.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/getu0.c)

- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-getu0-c-l4-sgetu0"></a>[`sgetu0`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/getu0.c#L4) · `c` · L4
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-getu0-c-l56-dgetu0"></a>[`dgetu0`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/getu0.c#L56) · `c` · L56
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-getu0-c-l108-cgetu0"></a>[`cgetu0`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/getu0.c#L108) · `c` · L108
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-getu0-c-l163-zgetu0"></a>[`zgetu0`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/getu0.c#L163) · `c` · L163

<a id="file-scipy-sparse-linalg-_propack-propack-src-gs-c"></a>

## [`scipy/sparse/linalg/_propack/PROPACK/src/gs.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/gs.c)

- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-gs-c-l4-smgs"></a>[`smgs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/gs.c#L4) · `c` · L4
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-gs-c-l38-dmgs"></a>[`dmgs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/gs.c#L38) · `c` · L38
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-gs-c-l72-cmgs"></a>[`cmgs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/gs.c#L72) · `c` · L72
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-gs-c-l101-zmgs"></a>[`zmgs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/gs.c#L101) · `c` · L101
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-gs-c-l130-scgs"></a>[`scgs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/gs.c#L130) · `c` · L130
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-gs-c-l161-dcgs"></a>[`dcgs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/gs.c#L161) · `c` · L161
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-gs-c-l192-ccgs"></a>[`ccgs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/gs.c#L192) · `c` · L192
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-gs-c-l223-zcgs"></a>[`zcgs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/gs.c#L223) · `c` · L223
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-gs-c-l254-sreorth"></a>[`sreorth`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/gs.c#L254) · `c` · L254
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-gs-c-l281-dreorth"></a>[`dreorth`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/gs.c#L281) · `c` · L281
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-gs-c-l309-creorth"></a>[`creorth`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/gs.c#L309) · `c` · L309
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-gs-c-l337-zreorth"></a>[`zreorth`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/gs.c#L337) · `c` · L337

<a id="file-scipy-sparse-linalg-_propack-propack-src-include-blaslapack_declarations-h"></a>

## [`scipy/sparse/linalg/_propack/PROPACK/src/include/blaslapack_declarations.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/include/blaslapack_declarations.h)

- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-include-blaslapack_declarations-h-l62-cdotc"></a>[`cdotc_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/include/blaslapack_declarations.h#L62) · `cpp` · L62
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-include-blaslapack_declarations-h-l99-zdotc"></a>[`zdotc_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/include/blaslapack_declarations.h#L99) · `cpp` · L99

<a id="file-scipy-sparse-linalg-_propack-propack-src-include-common-h"></a>

## [`scipy/sparse/linalg/_propack/PROPACK/src/include/common.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/include/common.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_propack-propack-src-include-gemm_overwrite-h"></a>

## [`scipy/sparse/linalg/_propack/PROPACK/src/include/gemm_overwrite.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/include/gemm_overwrite.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_propack-propack-src-include-getu0-h"></a>

## [`scipy/sparse/linalg/_propack/PROPACK/src/include/getu0.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/include/getu0.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_propack-propack-src-include-gs-h"></a>

## [`scipy/sparse/linalg/_propack/PROPACK/src/include/gs.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/include/gs.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_propack-propack-src-include-lanbpro-h"></a>

## [`scipy/sparse/linalg/_propack/PROPACK/src/include/lanbpro.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/include/lanbpro.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_propack-propack-src-include-ritzvec-h"></a>

## [`scipy/sparse/linalg/_propack/PROPACK/src/include/ritzvec.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/include/ritzvec.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-linalg-_propack-propack-src-lanbpro-c"></a>

## [`scipy/sparse/linalg/_propack/PROPACK/src/lanbpro.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lanbpro.c)

- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-lanbpro-c-l6-int-min"></a>[`int_min`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lanbpro.c#L6) · `c` · L6
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-lanbpro-c-l7-int-max"></a>[`int_max`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lanbpro.c#L7) · `c` · L7
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-lanbpro-c-l17-ssafescal"></a>[`ssafescal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lanbpro.c#L17) · `c` · L17
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-lanbpro-c-l42-dsafescal"></a>[`dsafescal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lanbpro.c#L42) · `c` · L42
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-lanbpro-c-l67-csafescal"></a>[`csafescal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lanbpro.c#L67) · `c` · L67
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-lanbpro-c-l92-zsafescal"></a>[`zsafescal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lanbpro.c#L92) · `c` · L92
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-lanbpro-c-l110-slanbpro"></a>[`slanbpro`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lanbpro.c#L110) · `c` · L110
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-lanbpro-c-l498-dlanbpro"></a>[`dlanbpro`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lanbpro.c#L498) · `c` · L498
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-lanbpro-c-l883-clanbpro"></a>[`clanbpro`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lanbpro.c#L883) · `c` · L883
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-lanbpro-c-l1267-zlanbpro"></a>[`zlanbpro`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lanbpro.c#L1267) · `c` · L1267

<a id="file-scipy-sparse-linalg-_propack-propack-src-lansvd-c"></a>

## [`scipy/sparse/linalg/_propack/PROPACK/src/lansvd.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lansvd.c)

- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-lansvd-c-l13-int-min"></a>[`int_min`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lansvd.c#L13) · `c` · L13
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-lansvd-c-l14-int-max"></a>[`int_max`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lansvd.c#L14) · `c` · L14
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-lansvd-c-l17-slansvd"></a>[`slansvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lansvd.c#L17) · `c` · L17
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-lansvd-c-l160-dlansvd"></a>[`dlansvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lansvd.c#L160) · `c` · L160
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-lansvd-c-l303-clansvd"></a>[`clansvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lansvd.c#L303) · `c` · L303
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-lansvd-c-l449-zlansvd"></a>[`zlansvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lansvd.c#L449) · `c` · L449

<a id="file-scipy-sparse-linalg-_propack-propack-src-lansvd_irl-c"></a>

## [`scipy/sparse/linalg/_propack/PROPACK/src/lansvd_irl.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lansvd_irl.c)

- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-lansvd_irl-c-l12-int-min"></a>[`int_min`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lansvd_irl.c#L12) · `c` · L12
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-lansvd_irl-c-l13-int-max"></a>[`int_max`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lansvd_irl.c#L13) · `c` · L13
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-lansvd_irl-c-l16-slansvd-irl"></a>[`slansvd_irl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lansvd_irl.c#L16) · `c` · L16
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-lansvd_irl-c-l252-dlansvd-irl"></a>[`dlansvd_irl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lansvd_irl.c#L252) · `c` · L252
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-lansvd_irl-c-l485-clansvd-irl"></a>[`clansvd_irl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lansvd_irl.c#L485) · `c` · L485
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-lansvd_irl-c-l716-zlansvd-irl"></a>[`zlansvd_irl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/lansvd_irl.c#L716) · `c` · L716

<a id="file-scipy-sparse-linalg-_propack-propack-src-ritzvec-c"></a>

## [`scipy/sparse/linalg/_propack/PROPACK/src/ritzvec.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/ritzvec.c)

- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-ritzvec-c-l4-sritzvec"></a>[`sritzvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/ritzvec.c#L4) · `c` · L4
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-ritzvec-c-l47-dritzvec"></a>[`dritzvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/ritzvec.c#L47) · `c` · L47
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-ritzvec-c-l90-critzvec"></a>[`critzvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/ritzvec.c#L90) · `c` · L90
- [ ] <a id="scipy-sparse-linalg-_propack-propack-src-ritzvec-c-l137-zritzvec"></a>[`zritzvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/PROPACK/src/ritzvec.c#L137) · `c` · L137

<a id="file-scipy-sparse-linalg-_propack-_propackmodule-c"></a>

## [`scipy/sparse/linalg/_propack/_propackmodule.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/_propackmodule.c)

- [ ] <a id="scipy-sparse-linalg-_propack-_propackmodule-c-l30-propack-callback-s-thunk"></a>[`propack_callback_s_thunk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/_propackmodule.c#L30) · `c` · L30
- [ ] <a id="scipy-sparse-linalg-_propack-_propackmodule-c-l84-propack-callback-d-thunk"></a>[`propack_callback_d_thunk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/_propackmodule.c#L84) · `c` · L84
- [ ] <a id="scipy-sparse-linalg-_propack-_propackmodule-c-l139-propack-callback-c-thunk"></a>[`propack_callback_c_thunk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/_propackmodule.c#L139) · `c` · L139
- [ ] <a id="scipy-sparse-linalg-_propack-_propackmodule-c-l194-propack-callback-z-thunk"></a>[`propack_callback_z_thunk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/_propackmodule.c#L194) · `c` · L194
- [ ] <a id="scipy-sparse-linalg-_propack-_propackmodule-c-l254-propack-slansvd"></a>[`propack_slansvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/_propackmodule.c#L254) · `c` · L254
- [ ] <a id="scipy-sparse-linalg-_propack-_propackmodule-c-l327-propack-dlansvd"></a>[`propack_dlansvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/_propackmodule.c#L327) · `c` · L327
- [ ] <a id="scipy-sparse-linalg-_propack-_propackmodule-c-l398-propack-clansvd"></a>[`propack_clansvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/_propackmodule.c#L398) · `c` · L398
- [ ] <a id="scipy-sparse-linalg-_propack-_propackmodule-c-l471-propack-zlansvd"></a>[`propack_zlansvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/_propackmodule.c#L471) · `c` · L471
- [ ] <a id="scipy-sparse-linalg-_propack-_propackmodule-c-l545-propack-slansvd-irl"></a>[`propack_slansvd_irl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/_propackmodule.c#L545) · `c` · L545
- [ ] <a id="scipy-sparse-linalg-_propack-_propackmodule-c-l619-propack-dlansvd-irl"></a>[`propack_dlansvd_irl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/_propackmodule.c#L619) · `c` · L619
- [ ] <a id="scipy-sparse-linalg-_propack-_propackmodule-c-l693-propack-clansvd-irl"></a>[`propack_clansvd_irl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/_propackmodule.c#L693) · `c` · L693
- [ ] <a id="scipy-sparse-linalg-_propack-_propackmodule-c-l768-propack-zlansvd-irl"></a>[`propack_zlansvd_irl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/_propackmodule.c#L768) · `c` · L768
- [ ] <a id="scipy-sparse-linalg-_propack-_propackmodule-c-l855-propack-exec"></a>[`propack_exec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/_propackmodule.c#L855) · `c` · L855
- [ ] <a id="scipy-sparse-linalg-_propack-_propackmodule-c-l894-pyinit-propack"></a>[`PyInit__propack`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_propack/_propackmodule.c#L894) · `c` · L894

<a id="file-scipy-sparse-linalg-_special_sparse_arrays-py"></a>

## [`scipy/sparse/linalg/_special_sparse_arrays.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py)

- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l10-laplaciannd"></a>[`LaplacianNd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L10) · `class` · L10
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l245-laplaciannd-init"></a>[`LaplacianNd.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L245) · `method` · L245
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l262-laplaciannd-eigenvalue-ordering"></a>[`LaplacianNd._eigenvalue_ordering`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L262) · `method` · L262
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l293-laplaciannd-eigenvalues"></a>[`LaplacianNd.eigenvalues`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L293) · `method` · L293
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l310-laplaciannd-ev1d"></a>[`LaplacianNd._ev1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L310) · `method` · L310
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l336-laplaciannd-one-eve"></a>[`LaplacianNd._one_eve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L336) · `method` · L336
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l346-laplaciannd-eigenvectors"></a>[`LaplacianNd.eigenvectors`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L346) · `method` · L346
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l373-laplaciannd-toarray"></a>[`LaplacianNd.toarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L373) · `method` · L373
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l437-laplaciannd-tosparse"></a>[`LaplacianNd.tosparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L437) · `method` · L437
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l478-laplaciannd-matvec"></a>[`LaplacianNd._matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L478) · `method` · L478
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l511-laplaciannd-matmat"></a>[`LaplacianNd._matmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L511) · `method` · L511
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l514-laplaciannd-adjoint"></a>[`LaplacianNd._adjoint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L514) · `method` · L514
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l517-laplaciannd-transpose"></a>[`LaplacianNd._transpose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L517) · `method` · L517
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l521-sakurai"></a>[`Sakurai`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L521) · `class` · L521
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l612-sakurai-init"></a>[`Sakurai.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L612) · `method` · L612
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l618-sakurai-eigenvalues"></a>[`Sakurai.eigenvalues`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L618) · `method` · L618
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l637-sakurai-tobanded"></a>[`Sakurai.tobanded`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L637) · `method` · L637
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l646-sakurai-tosparse"></a>[`Sakurai.tosparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L646) · `method` · L646
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l657-sakurai-toarray"></a>[`Sakurai.toarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L657) · `method` · L657
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l660-sakurai-matvec"></a>[`Sakurai._matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L660) · `method` · L660
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l676-sakurai-matmat"></a>[`Sakurai._matmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L676) · `method` · L676
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l684-sakurai-adjoint"></a>[`Sakurai._adjoint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L684) · `method` · L684
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l687-sakurai-transpose"></a>[`Sakurai._transpose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L687) · `method` · L687
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l691-mikotam"></a>[`MikotaM`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L691) · `class` · L691
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l715-mikotam-init"></a>[`MikotaM.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L715) · `method` · L715
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l720-mikotam-diag"></a>[`MikotaM._diag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L720) · `method` · L720
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l725-mikotam-tobanded"></a>[`MikotaM.tobanded`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L725) · `method` · L725
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l728-mikotam-tosparse"></a>[`MikotaM.tosparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L728) · `method` · L728
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l733-mikotam-toarray"></a>[`MikotaM.toarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L733) · `method` · L733
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l736-mikotam-matvec"></a>[`MikotaM._matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L736) · `method` · L736
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l745-mikotam-matmat"></a>[`MikotaM._matmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L745) · `method` · L745
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l753-mikotam-adjoint"></a>[`MikotaM._adjoint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L753) · `method` · L753
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l756-mikotam-transpose"></a>[`MikotaM._transpose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L756) · `method` · L756
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l760-mikotak"></a>[`MikotaK`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L760) · `class` · L760
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l785-mikotak-init"></a>[`MikotaK.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L785) · `method` · L785
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l795-mikotak-tobanded"></a>[`MikotaK.tobanded`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L795) · `method` · L795
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l798-mikotak-tosparse"></a>[`MikotaK.tosparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L798) · `method` · L798
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l803-mikotak-toarray"></a>[`MikotaK.toarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L803) · `method` · L803
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l806-mikotak-matvec"></a>[`MikotaK._matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L806) · `method` · L806
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l824-mikotak-matmat"></a>[`MikotaK._matmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L824) · `method` · L824
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l832-mikotak-adjoint"></a>[`MikotaK._adjoint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L832) · `method` · L832
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l835-mikotak-transpose"></a>[`MikotaK._transpose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L835) · `method` · L835
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l839-mikotapair"></a>[`MikotaPair`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L839) · `class` · L839
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l928-mikotapair-init"></a>[`MikotaPair.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L928) · `method` · L928
- [ ] <a id="scipy-sparse-linalg-_special_sparse_arrays-py-l935-mikotapair-eigenvalues"></a>[`MikotaPair.eigenvalues`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_special_sparse_arrays.py#L935) · `method` · L935

<a id="file-scipy-sparse-linalg-_svdp-py"></a>

## [`scipy/sparse/linalg/_svdp.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_svdp.py)

- [ ] <a id="scipy-sparse-linalg-_svdp-py-l34-aprod"></a>[`_AProd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_svdp.py#L34) · `class` · L34
- [ ] <a id="scipy-sparse-linalg-_svdp-py-l41-aprod-init"></a>[`_AProd.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_svdp.py#L41) · `method` · L41
- [ ] <a id="scipy-sparse-linalg-_svdp-py-l47-aprod-call"></a>[`_AProd.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_svdp.py#L47) · `method` · L47
- [ ] <a id="scipy-sparse-linalg-_svdp-py-l54-aprod-shape"></a>[`_AProd.shape`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_svdp.py#L54) · `method` · L54
- [ ] <a id="scipy-sparse-linalg-_svdp-py-l58-aprod-dtype"></a>[`_AProd.dtype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_svdp.py#L58) · `method` · L58
- [ ] <a id="scipy-sparse-linalg-_svdp-py-l65-svdp"></a>[`_svdp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_svdp.py#L65) · `function` · L65

<a id="file-scipy-sparse-linalg-dsolve-py"></a>

## [`scipy/sparse/linalg/dsolve.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/dsolve.py)

- [ ] <a id="scipy-sparse-linalg-dsolve-py-l15-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/dsolve.py#L15) · `function` · L15
- [ ] <a id="scipy-sparse-linalg-dsolve-py-l19-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/dsolve.py#L19) · `function` · L19

<a id="file-scipy-sparse-linalg-eigen-py"></a>

## [`scipy/sparse/linalg/eigen.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/eigen.py)

- [ ] <a id="scipy-sparse-linalg-eigen-py-l14-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/eigen.py#L14) · `function` · L14
- [ ] <a id="scipy-sparse-linalg-eigen-py-l18-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/eigen.py#L18) · `function` · L18

<a id="file-scipy-sparse-linalg-interface-py"></a>

## [`scipy/sparse/linalg/interface.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/interface.py)

- [ ] <a id="scipy-sparse-linalg-interface-py-l13-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/interface.py#L13) · `function` · L13
- [ ] <a id="scipy-sparse-linalg-interface-py-l17-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/interface.py#L17) · `function` · L17

<a id="file-scipy-sparse-linalg-isolve-py"></a>

## [`scipy/sparse/linalg/isolve.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/isolve.py)

- [ ] <a id="scipy-sparse-linalg-isolve-py-l15-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/isolve.py#L15) · `function` · L15
- [ ] <a id="scipy-sparse-linalg-isolve-py-l19-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/isolve.py#L19) · `function` · L19

<a id="file-scipy-sparse-linalg-matfuncs-py"></a>

## [`scipy/sparse/linalg/matfuncs.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/matfuncs.py)

- [ ] <a id="scipy-sparse-linalg-matfuncs-py-l11-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/matfuncs.py#L11) · `function` · L11
- [ ] <a id="scipy-sparse-linalg-matfuncs-py-l15-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/matfuncs.py#L15) · `function` · L15
