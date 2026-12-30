#!/bin/bash
# cas A : 72 tuples (codage maison : e_i = bit i-1), puis cas A sans aucun fixage de tuple, puis B0 sans contraintes du cas B
B="0 0 1 1 2 2 4 3 8 4 16 5 32 6 64 6 128 6"; X="96 1 160 2 192 3"
for t1 in 3 4 5;do for t2 in 3 4 5;do for t3 in 4 5;do for t4 in 3 5;do for t5 in 3 4;do
 echo "A $t1$t2$t3$t4$t5 $(./dfs 8 7 <<< "$B $X 33 $t1 34 $t2 36 $t3 40 $t4 48 $t5")"; done;done;done;done;done
echo "A x_ij fixes seulement : $(timeout 3000 ./dfs 8 7 <<< "$B $X")"
echo "A voisinage de 0 seulement : $(timeout 1200 ./dfs 8 7 <<< "$B")"
echo "B0 sans contraintes B : $(timeout 1800 ./dfs 8 7 <<< "0 0 1 1 2 2 4 3 8 4 16 6 32 6 64 6 128 6")"
