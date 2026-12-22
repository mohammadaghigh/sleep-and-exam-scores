"""Create the synthetic student data used in this project.

The rules below decide how much sleep really changes an exam score. The analysis does not
see them, so its answer can be compared with true_effect() at the end.

    stress, job hours, prior grade  ->  sleep
    stress, job hours, prior grade  ->  exam score
    sleep  ->  alertness  ->  exam score
"""
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 5
OUT = Path(__file__).parent / "data"


def true_effect(hours):
    """Points on a 100-point exam, compared with 7 hours of sleep. All of it works through alertness.

    Every hour below 7.5 costs more than the one before it. Sleep beyond 7.5 hours adds nothing.
    """
    curve = lambda h: -1.1 * np.clip(7.5 - np.asarray(h, dtype=float), 0, None) ** 1.6
    return curve(hours) - curve(7)



def make_students(rng, n=2400):
    prior = rng.normal(68, 10, n).clip(35, 98)
    job = np.where(rng.random(n) < 0.42, rng.gamma(4, 4.2, n), 0).clip(0, 40)
    stress = (5 + 0.06 * job - 0.04 * (prior - 68) + rng.normal(0, 1.6, n)).clip(0, 10)
    study = (13 + 0.12 * (prior - 68) - 0.16 * job + rng.normal(0, 4, n)).clip(0, 40)

    sleep = 7.25 - 0.27 * (stress - 5) - 0.035 * job + 0.012 * (prior - 68) + rng.normal(0, 0.75, n)
    sleep = np.round(sleep.clip(3.5, 10), 1)
    alertness = 6 + 0.4 * true_effect(sleep) + rng.normal(0, 0.8, n)
    score = (
        66
        + 2.5 * (alertness - 6)
        + 0.62 * (prior - 68)
        + 0.45 * (study - 13)
        - 1.5 * (stress - 5)
        - 0.14 * job
        + rng.normal(0, 6, n)
    ).clip(0, 100)

    return pd.DataFrame(
        {
            "student_id": np.arange(1, n + 1),
            "sleep_hours": sleep,
            "prior_grade": prior.round(1),
            "study_hours_week": study.round(1),
            "job_hours_week": job.round(1),
            "stress_0_10": stress.round(1),
            "alertness_0_10": alertness.clip(0, 10).round(1),
            "exam_score": score.round(1),
        }
    )


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    df = make_students(np.random.default_rng(SEED))
    df.to_csv(OUT / "students.csv", index=False)
    print(len(df), "students")
