import math

def apply_fiducial_cuts(px, py, pz, proton=False):
    momentum = math.sqrt(px*px + py*py + pz*pz)
    theta = math.atan2(math.sqrt(px*px + py*py), pz)
    phi = math.degrees(math.atan2(py, px))

    phi_cuts = [ (0, 26), (34, 86), (94, 146), (154, 176) ]
    momentum_cut = 0.375 # in GeV
    costheta_cut = 0.985

    if proton and not momentum > momentum_cut:
        return False
    
    if math.cos(theta) > costheta_cut:
        return False
    
    for cut in phi_cuts:
        if cut[0] < phi < cut[1]:
            return True
        return False

