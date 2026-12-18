from skfuzzy import control as ctrl

def build_rules(v):
    t, hr, rr, sp, sbp, p, g, out = (
        v['temp'], v['hr'], v['rr'], v['spo2'],
        v['sbp'], v['pain'], v['gcs'], v['gravite']
    )

    rules = [
        
        ctrl.Rule(g['coma'], out['critique']),
        ctrl.Rule(sp['hypoxie_severe'] & hr['tachy_severe'], out['critique']),
        ctrl.Rule(sbp['hypotension'] & hr['tachy_severe'], out['critique']),
        ctrl.Rule(t['hyperthermie'] & g['confus'], out['critique']),
        ctrl.Rule(rr['tachypnee_severe'] & sp['hypoxie'], out['critique']),
        ctrl.Rule(p['severe'] & g['coma'], out['critique']),

        
        ctrl.Rule(t['hyperthermie'] & hr['tachycardie'], out['elevee']),
        ctrl.Rule(sbp['hypotension'] & p['severe'], out['elevee']),
        ctrl.Rule(sp['hypoxie'] & rr['tachypnee'], out['elevee']),
        ctrl.Rule(p['severe'] & t['fievre'], out['elevee']),
        ctrl.Rule(g['confus'] & hr['tachycardie'], out['elevee']),
        ctrl.Rule(t['fievre'] & rr['tachypnee'] & p['moderee'], out['elevee']),
        ctrl.Rule(sbp['hypertension'] & g['confus'], out['elevee']),
        ctrl.Rule(hr['bradycardie'] & g['confus'], out['elevee']),


        ctrl.Rule(t['fievre'] & p['moderee'], out['moderee']),
        ctrl.Rule(hr['tachycardie'] & p['moderee'], out['moderee']),
        ctrl.Rule(rr['tachypnee'] & p['moderee'], out['moderee']),
        ctrl.Rule(sp['normale'] & sbp['hypotension'] & p['faible'], out['moderee']),
        ctrl.Rule(t['normal'] & hr['tachycardie'], out['moderee']),
        ctrl.Rule(sbp['hypertension'] & t['normal'], out['moderee']),
        ctrl.Rule(p['moderee'] & g['normal'], out['moderee']),


        ctrl.Rule(t['normal'] & hr['normal'] & sp['normale']
                & p['faible'] & g['normal'], out['faible']),
        ctrl.Rule(t['normal'] & hr['normal'] & p['faible'], out['faible']),
        ctrl.Rule(sp['normale'] & g['normal'] & p['faible'], out['faible']),
        ctrl.Rule(t['normal'] & sbp['normale'] & p['faible'], out['faible']),
        ctrl.Rule(hr['normal'] & rr['normal'] & p['faible'], out['faible']),
    ]
    return rules