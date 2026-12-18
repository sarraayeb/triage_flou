import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

def build_fuzzy_system():
    temp = ctrl.Antecedent(np.arange(34, 43, 0.1), 'temperature')
    hr   = ctrl.Antecedent(np.arange(30, 201, 1),  'heart_rate')
    rr   = ctrl.Antecedent(np.arange(5, 41, 0.5),  'respiratory_rate')
    spo2 = ctrl.Antecedent(np.arange(50, 101, 0.5),'spo2')
    sbp  = ctrl.Antecedent(np.arange(50, 251, 1),  'systolic_bp')
    pain = ctrl.Antecedent(np.arange(0, 11, 0.1),  'pain_score')
    gcs  = ctrl.Antecedent(np.arange(3, 16, 0.1),  'gcs_total')
    gravite = ctrl.Consequent(np.arange(0, 101, 1), 'gravite')

    temp['hypothermie']  = fuzz.trapmf(temp.universe, [34, 34, 35, 36])
    temp['normal']       = fuzz.trimf(temp.universe, [36, 37, 38])
    temp['fievre']       = fuzz.trimf(temp.universe, [37.5, 38.5, 39.5])
    temp['hyperthermie'] = fuzz.trapmf(temp.universe, [39, 40, 42, 42])

    hr['bradycardie']  = fuzz.trapmf(hr.universe, [30, 30, 50, 60])
    hr['normal']       = fuzz.trimf(hr.universe, [60, 80, 100])
    hr['tachycardie']  = fuzz.trimf(hr.universe, [100, 120, 140])
    hr['tachy_severe'] = fuzz.trapmf(hr.universe, [140, 160, 200, 200])

    rr['normal']           = fuzz.trimf(rr.universe, [8, 14, 20])
    rr['tachypnee']        = fuzz.trimf(rr.universe, [20, 25, 30])
    rr['tachypnee_severe'] = fuzz.trapmf(rr.universe, [30, 35, 40, 40])

    spo2['hypoxie_severe'] = fuzz.trapmf(spo2.universe, [50, 50, 85, 90])
    spo2['hypoxie']        = fuzz.trimf(spo2.universe, [85, 90, 94])
    spo2['normale']        = fuzz.trapmf(spo2.universe, [94, 96, 100, 100])

    sbp['hypotension']  = fuzz.trapmf(sbp.universe, [50, 50, 80, 90])
    sbp['normale']      = fuzz.trimf(sbp.universe, [90, 120, 140])
    sbp['hypertension'] = fuzz.trapmf(sbp.universe, [140, 160, 250, 250])

    pain['faible']  = fuzz.trimf(pain.universe, [0, 0, 3])
    pain['moderee'] = fuzz.trimf(pain.universe, [2, 5, 7])
    pain['severe']  = fuzz.trapmf(pain.universe, [6, 8, 10, 10])

    gcs['coma']   = fuzz.trapmf(gcs.universe, [3, 3, 8, 9])
    gcs['confus'] = fuzz.trimf(gcs.universe, [8, 11, 14])
    gcs['normal'] = fuzz.trapmf(gcs.universe, [14, 15, 15, 15])

    gravite['faible']   = fuzz.trimf(gravite.universe, [0, 0, 30])
    gravite['moderee']  = fuzz.trimf(gravite.universe, [25, 50, 70])
    gravite['elevee']   = fuzz.trimf(gravite.universe, [65, 80, 90])
    gravite['critique'] = fuzz.trapmf(gravite.universe, [85, 95, 100, 100])

    return {'temp': temp, 'hr': hr, 'rr': rr, 'spo2': spo2,
            'sbp': sbp, 'pain': pain, 'gcs': gcs, 'gravite': gravite}