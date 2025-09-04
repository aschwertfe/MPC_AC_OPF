\ LP format - for model browsing. Use MPS format to capture full model detail.
Minimize
  4 p_icg_0_0 + 3 p_icg_0_1 + 10 p_icg_0_2 + p_icg_0_3 + 4 p_icg_1_0
   + 3 p_icg_1_1 + 10 p_icg_1_2 + p_icg_1_3 + 4 p_icg_2_0 + 3 p_icg_2_1
   + 10 p_icg_2_2 + p_icg_2_3 + 4 p_icg_3_0 + 3 p_icg_3_1 + 10 p_icg_3_2
   + p_icg_3_3
Subject To
 powerInLine(k0,i0,j1): - 21.78217821782178 v_k0_i1 + S_k0_i0_j1
   = -2396.039603960396
 powerInLine(k0,i0,j2): - 21.78217821782178 v_k0_i2 + S_k0_i0_j2
   = -2396.039603960396
 powerInLine(k1,i0,j1): - 21.78217821782178 v_k1_i1 + S_k1_i0_j1
   = -2396.039603960396
 powerInLine(k1,i0,j2): - 21.78217821782178 v_k1_i2 + S_k1_i0_j2
   = -2396.039603960396
 powerInLine(k2,i0,j1): - 21.78217821782178 v_k2_i1 + S_k2_i0_j1
   = -2396.039603960396
 powerInLine(k2,i0,j2): - 21.78217821782178 v_k2_i2 + S_k2_i0_j2
   = -2396.039603960396
 powerInLine(k3,i0,j1): - 21.78217821782178 v_k3_i1 + S_k3_i0_j1
   = -2396.039603960396
 powerInLine(k3,i0,j2): - 21.78217821782178 v_k3_i2 + S_k3_i0_j2
   = -2396.039603960396
 powerFlowNode0: - S_k0_i0_j1 - S_k0_i0_j2 + p_0_0 = 9.406591762998534
 powerFlowNode1: - S_k0_i1_j0 - S_k0_i1_j2 + p_0_1 = 14.76181948382414
 powerFlowNode2: - S_k0_i2_j1 - S_k0_i2_j0 - S_k0_i2_j3 + p_0_2 = 0
 powerFlowNode3: - S_k0_i3_j2 + p_0_3 = 0
 powerFlowNode0: - S_k1_i0_j1 - S_k1_i0_j2 + p_1_0 = 15.10610472997219
 powerFlowNode1: - S_k1_i1_j0 - S_k1_i1_j2 + p_1_1 = 15.71917409446363
 powerFlowNode2: - S_k1_i2_j1 - S_k1_i2_j0 - S_k1_i2_j3 + p_1_2 = 0
 powerFlowNode3: - S_k1_i3_j2 + p_1_3 = 0
 powerFlowNode0: - S_k2_i0_j1 - S_k2_i0_j2 + p_2_0 = 14.91112738630162
 powerFlowNode1: - S_k2_i1_j0 - S_k2_i1_j2 + p_2_1 = 14.56781818894827
 powerFlowNode2: - S_k2_i2_j1 - S_k2_i2_j0 - S_k2_i2_j3 + p_2_2 = 0
 powerFlowNode3: - S_k2_i3_j2 + p_2_3 = 0
 powerFlowNode0: - S_k3_i0_j1 - S_k3_i0_j2 + p_3_0 = 14.35259277319033
 powerFlowNode1: - S_k3_i1_j0 - S_k3_i1_j2 + p_3_1 = 15.15506955550315
 powerFlowNode2: - S_k3_i2_j1 - S_k3_i2_j0 - S_k3_i2_j3 + p_3_2 = 0
 powerFlowNode3: - S_k3_i3_j2 + p_3_3 = 0
 powerPlant: - p_icg_0_0 + 10 z_0_0 >= -5
 powerPlant: p_icg_0_0 - 5 z_0_0 >= 0
 powerPlant: p_icg_0_0 <= 16.99999999989621
 powerPlant: p_icg_0_0 >= 12.99999999989621
 powerPlant: - p_icg_1_0 + 10 z_1_0 >= -5
 powerPlant: p_icg_1_0 - 5 z_1_0 >= 0
 powerPlant: - p_icg_0_0 + p_icg_1_0 <= 2
 powerPlant: - p_icg_0_0 + p_icg_1_0 >= -2
 powerPlant: - p_icg_2_0 + 10 z_2_0 >= -5
 powerPlant: p_icg_2_0 - 5 z_2_0 >= 0
 powerPlant: - p_icg_1_0 + p_icg_2_0 <= 2
 powerPlant: - p_icg_1_0 + p_icg_2_0 >= -2
 powerPlant: - p_icg_3_0 + 10 z_3_0 >= -5
 powerPlant: p_icg_3_0 - 5 z_3_0 >= 0
 powerPlant: - p_icg_2_0 + p_icg_3_0 <= 2
 powerPlant: - p_icg_2_0 + p_icg_3_0 >= -2
 powerPlant: - p_icg_0_1 + 7 z_0_1 >= -3
 powerPlant: p_icg_0_1 - 3 z_0_1 >= 0
 powerPlant: p_icg_0_1 <= 12
 powerPlant: p_icg_0_1 >= 8
 powerPlant: - p_icg_1_1 + 7 z_1_1 >= -3
 powerPlant: p_icg_1_1 - 3 z_1_1 >= 0
 powerPlant: - p_icg_0_1 + p_icg_1_1 <= 2
 powerPlant: - p_icg_0_1 + p_icg_1_1 >= -2
 powerPlant: - p_icg_2_1 + 7 z_2_1 >= -3
 powerPlant: p_icg_2_1 - 3 z_2_1 >= 0
 powerPlant: - p_icg_1_1 + p_icg_2_1 <= 2
 powerPlant: - p_icg_1_1 + p_icg_2_1 >= -2
 powerPlant: - p_icg_3_1 + 7 z_3_1 >= -3
 powerPlant: p_icg_3_1 - 3 z_3_1 >= 0
 powerPlant: - p_icg_2_1 + p_icg_3_1 <= 2
 powerPlant: - p_icg_2_1 + p_icg_3_1 >= -2
 powerPlant: - p_icg_0_2 + 14 z_0_2 >= -6
 powerPlant: p_icg_0_2 - 6 z_0_2 >= 0
 powerPlant: p_icg_0_2 <= 14.82599970272018
 powerPlant: p_icg_0_2 >= 4.825999702720178
 powerPlant: - p_icg_1_2 + 14 z_1_2 >= -6
 powerPlant: p_icg_1_2 - 6 z_1_2 >= 0
 powerPlant: - p_icg_0_2 + p_icg_1_2 <= 5
 powerPlant: - p_icg_0_2 + p_icg_1_2 >= -5
 powerPlant: - p_icg_2_2 + 14 z_2_2 >= -6
 powerPlant: p_icg_2_2 - 6 z_2_2 >= 0
 powerPlant: - p_icg_1_2 + p_icg_2_2 <= 5
 powerPlant: - p_icg_1_2 + p_icg_2_2 >= -5
 powerPlant: - p_icg_3_2 + 14 z_3_2 >= -6
 powerPlant: p_icg_3_2 - 6 z_3_2 >= 0
 powerPlant: - p_icg_2_2 + p_icg_3_2 <= 5
 powerPlant: - p_icg_2_2 + p_icg_3_2 >= -5
 powerPlant: - p_icg_0_3 + 7 z_0_3 >= -5
 powerPlant: p_icg_0_3 - 5 z_0_3 >= 0
 powerPlant: p_icg_0_3 <= 3
 powerPlant: p_icg_0_3 >= -3
 powerPlant: - p_icg_1_3 + 7 z_1_3 >= -5
 powerPlant: p_icg_1_3 - 5 z_1_3 >= 0
 powerPlant: - p_icg_0_3 + p_icg_1_3 <= 3
 powerPlant: - p_icg_0_3 + p_icg_1_3 >= -3
 powerPlant: - p_icg_2_3 + 7 z_2_3 >= -5
 powerPlant: p_icg_2_3 - 5 z_2_3 >= 0
 powerPlant: - p_icg_1_3 + p_icg_2_3 <= 3
 powerPlant: - p_icg_1_3 + p_icg_2_3 >= -3
 powerPlant: - p_icg_3_3 + 7 z_3_3 >= -5
 powerPlant: p_icg_3_3 - 5 z_3_3 >= 0
 powerPlant: - p_icg_2_3 + p_icg_3_3 <= 3
 powerPlant: - p_icg_2_3 + p_icg_3_3 >= -3
 powerInLine(k0,i1,j0): - 21.78217821782178 v_k0_i1 + S_k0_i1_j0 + [
   0.198019801980198 v_k0_i1 ^2 ] = 0
 powerInLine(k0,i2,j1): S_k0_i2_j1 + [
   - 0.198019801980198 v_k0_i1 * v_k0_i2 + 0.198019801980198 v_k0_i2 ^2 ]
   = 0
 powerInLine(k0,i1,j2): S_k0_i1_j2 + [ 0.198019801980198 v_k0_i1 ^2
   - 0.198019801980198 v_k0_i1 * v_k0_i2 ] = 0
 powerInLine(k0,i2,j0): - 21.78217821782178 v_k0_i2 + S_k0_i2_j0 + [
   0.198019801980198 v_k0_i2 ^2 ] = 0
 powerInLine(k0,i2,j3): S_k0_i2_j3 + [ 0.198019801980198 v_k0_i2 ^2
   - 0.198019801980198 v_k0_i2 * v_k0_i3 ] = 0
 powerInLine(k0,i3,j2): S_k0_i3_j2 + [
   - 0.198019801980198 v_k0_i2 * v_k0_i3 + 0.198019801980198 v_k0_i3 ^2 ]
   = 0
 powerInLine(k1,i1,j0): - 21.78217821782178 v_k1_i1 + S_k1_i1_j0 + [
   0.198019801980198 v_k1_i1 ^2 ] = 0
 powerInLine(k1,i2,j1): S_k1_i2_j1 + [
   - 0.198019801980198 v_k1_i1 * v_k1_i2 + 0.198019801980198 v_k1_i2 ^2 ]
   = 0
 powerInLine(k1,i1,j2): S_k1_i1_j2 + [ 0.198019801980198 v_k1_i1 ^2
   - 0.198019801980198 v_k1_i1 * v_k1_i2 ] = 0
 powerInLine(k1,i2,j0): - 21.78217821782178 v_k1_i2 + S_k1_i2_j0 + [
   0.198019801980198 v_k1_i2 ^2 ] = 0
 powerInLine(k1,i2,j3): S_k1_i2_j3 + [ 0.198019801980198 v_k1_i2 ^2
   - 0.198019801980198 v_k1_i2 * v_k1_i3 ] = 0
 powerInLine(k1,i3,j2): S_k1_i3_j2 + [
   - 0.198019801980198 v_k1_i2 * v_k1_i3 + 0.198019801980198 v_k1_i3 ^2 ]
   = 0
 powerInLine(k2,i1,j0): - 21.78217821782178 v_k2_i1 + S_k2_i1_j0 + [
   0.198019801980198 v_k2_i1 ^2 ] = 0
 powerInLine(k2,i2,j1): S_k2_i2_j1 + [
   - 0.198019801980198 v_k2_i1 * v_k2_i2 + 0.198019801980198 v_k2_i2 ^2 ]
   = 0
 powerInLine(k2,i1,j2): S_k2_i1_j2 + [ 0.198019801980198 v_k2_i1 ^2
   - 0.198019801980198 v_k2_i1 * v_k2_i2 ] = 0
 powerInLine(k2,i2,j0): - 21.78217821782178 v_k2_i2 + S_k2_i2_j0 + [
   0.198019801980198 v_k2_i2 ^2 ] = 0
 powerInLine(k2,i2,j3): S_k2_i2_j3 + [ 0.198019801980198 v_k2_i2 ^2
   - 0.198019801980198 v_k2_i2 * v_k2_i3 ] = 0
 powerInLine(k2,i3,j2): S_k2_i3_j2 + [
   - 0.198019801980198 v_k2_i2 * v_k2_i3 + 0.198019801980198 v_k2_i3 ^2 ]
   = 0
 powerInLine(k3,i1,j0): - 21.78217821782178 v_k3_i1 + S_k3_i1_j0 + [
   0.198019801980198 v_k3_i1 ^2 ] = 0
 powerInLine(k3,i2,j1): S_k3_i2_j1 + [
   - 0.198019801980198 v_k3_i1 * v_k3_i2 + 0.198019801980198 v_k3_i2 ^2 ]
   = 0
 powerInLine(k3,i1,j2): S_k3_i1_j2 + [ 0.198019801980198 v_k3_i1 ^2
   - 0.198019801980198 v_k3_i1 * v_k3_i2 ] = 0
 powerInLine(k3,i2,j0): - 21.78217821782178 v_k3_i2 + S_k3_i2_j0 + [
   0.198019801980198 v_k3_i2 ^2 ] = 0
 powerInLine(k3,i2,j3): S_k3_i2_j3 + [ 0.198019801980198 v_k3_i2 ^2
   - 0.198019801980198 v_k3_i2 * v_k3_i3 ] = 0
 powerInLine(k3,i3,j2): S_k3_i3_j2 + [
   - 0.198019801980198 v_k3_i2 * v_k3_i3 + 0.198019801980198 v_k3_i3 ^2 ]
   = 0
 powerPlant: p_0_0 + [ - p_icg_0_0 * z_0_0 ] = 0
 powerPlant: p_1_0 + [ - p_icg_1_0 * z_1_0 ] = 0
 powerPlant: p_2_0 + [ - p_icg_2_0 * z_2_0 ] = 0
 powerPlant: p_3_0 + [ - p_icg_3_0 * z_3_0 ] = 0
 powerPlant: p_0_1 + [ - p_icg_0_1 * z_0_1 ] = 0
 powerPlant: p_1_1 + [ - p_icg_1_1 * z_1_1 ] = 0
 powerPlant: p_2_1 + [ - p_icg_2_1 * z_2_1 ] = 0
 powerPlant: p_3_1 + [ - p_icg_3_1 * z_3_1 ] = 0
 powerPlant: p_0_2 + [ - p_icg_0_2 * z_0_2 ] = 0
 powerPlant: p_1_2 + [ - p_icg_1_2 * z_1_2 ] = 0
 powerPlant: p_2_2 + [ - p_icg_2_2 * z_2_2 ] = 0
 powerPlant: p_3_2 + [ - p_icg_3_2 * z_3_2 ] = 0
 powerPlant: p_0_3 + [ - p_icg_0_3 * z_0_3 ] = 0
 powerPlant: p_1_3 + [ - p_icg_1_3 * z_1_3 ] = 0
 powerPlant: p_2_3 + [ - p_icg_2_3 * z_2_3 ] = 0
 powerPlant: p_3_3 + [ - p_icg_3_3 * z_3_3 ] = 0
Bounds
 1 <= v_k0_i1 <= 150
 1 <= v_k0_i2 <= 150
 1 <= v_k0_i3 <= 150
 1 <= v_k1_i1 <= 150
 1 <= v_k1_i2 <= 150
 1 <= v_k1_i3 <= 150
 1 <= v_k2_i1 <= 150
 1 <= v_k2_i2 <= 150
 1 <= v_k2_i3 <= 150
 1 <= v_k3_i1 <= 150
 1 <= v_k3_i2 <= 150
 1 <= v_k3_i3 <= 150
 -50 <= S_k0_i0_j1 <= 50
 -50 <= S_k0_i1_j0 <= 50
 -60 <= S_k0_i2_j1 <= 60
 -60 <= S_k0_i1_j2 <= 60
 -50 <= S_k0_i2_j0 <= 50
 -50 <= S_k0_i0_j2 <= 50
 -50 <= S_k0_i2_j3 <= 50
 -50 <= S_k0_i3_j2 <= 50
 -50 <= S_k1_i0_j1 <= 50
 -50 <= S_k1_i1_j0 <= 50
 -60 <= S_k1_i2_j1 <= 60
 -60 <= S_k1_i1_j2 <= 60
 -50 <= S_k1_i2_j0 <= 50
 -50 <= S_k1_i0_j2 <= 50
 -50 <= S_k1_i2_j3 <= 50
 -50 <= S_k1_i3_j2 <= 50
 -50 <= S_k2_i0_j1 <= 50
 -50 <= S_k2_i1_j0 <= 50
 -60 <= S_k2_i2_j1 <= 60
 -60 <= S_k2_i1_j2 <= 60
 -50 <= S_k2_i2_j0 <= 50
 -50 <= S_k2_i0_j2 <= 50
 -50 <= S_k2_i2_j3 <= 50
 -50 <= S_k2_i3_j2 <= 50
 -50 <= S_k3_i0_j1 <= 50
 -50 <= S_k3_i1_j0 <= 50
 -60 <= S_k3_i2_j1 <= 60
 -60 <= S_k3_i1_j2 <= 60
 -50 <= S_k3_i2_j0 <= 50
 -50 <= S_k3_i0_j2 <= 50
 -50 <= S_k3_i2_j3 <= 50
 -50 <= S_k3_i3_j2 <= 50
 -10 <= p_0_0 <= 15
 -10 <= p_icg_0_0 <= 15
 z_0_0 <= 1
 -10 <= p_0_1 <= 10
 -10 <= p_icg_0_1 <= 10
 z_0_1 <= 1
 -10 <= p_0_2 <= 20
 -10 <= p_icg_0_2 <= 20
 z_0_2 <= 1
 -10 <= p_0_3 <= 12
 -10 <= p_icg_0_3 <= 12
 z_0_3 <= 1
 -10 <= p_1_0 <= 15
 -10 <= p_icg_1_0 <= 15
 z_1_0 <= 1
 -10 <= p_1_1 <= 10
 -10 <= p_icg_1_1 <= 10
 z_1_1 <= 1
 -10 <= p_1_2 <= 20
 -10 <= p_icg_1_2 <= 20
 z_1_2 <= 1
 -10 <= p_1_3 <= 12
 -10 <= p_icg_1_3 <= 12
 z_1_3 <= 1
 -10 <= p_2_0 <= 15
 -10 <= p_icg_2_0 <= 15
 z_2_0 <= 1
 -10 <= p_2_1 <= 10
 -10 <= p_icg_2_1 <= 10
 z_2_1 <= 1
 -10 <= p_2_2 <= 20
 -10 <= p_icg_2_2 <= 20
 z_2_2 <= 1
 -10 <= p_2_3 <= 12
 -10 <= p_icg_2_3 <= 12
 z_2_3 <= 1
 -10 <= p_3_0 <= 15
 -10 <= p_icg_3_0 <= 15
 z_3_0 <= 1
 -10 <= p_3_1 <= 10
 -10 <= p_icg_3_1 <= 10
 z_3_1 <= 1
 -10 <= p_3_2 <= 20
 -10 <= p_icg_3_2 <= 20
 z_3_2 <= 1
 -10 <= p_3_3 <= 12
 -10 <= p_icg_3_3 <= 12
 z_3_3 <= 1
Generals
 z_0_0 z_0_1 z_0_2 z_0_3 z_1_0 z_1_1 z_1_2 z_1_3 z_2_0 z_2_1 z_2_2 z_2_3
 z_3_0 z_3_1 z_3_2 z_3_3
End
