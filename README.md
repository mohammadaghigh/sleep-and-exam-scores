# How many exam points is an hour of sleep worth?

Students who sleep five hours score 13 points lower than students who sleep seven. It is tempting to blame the sleep. But the same students also work more hours, have more stress and had lower grades before.

When those three things are held equal, the difference is 4 points. The other nine had nothing to do with sleep.

![Effect of sleep on the exam score](images/sleep_curve.png)

| Compared with 7 hours | Simple comparison | Python | R | True effect |
| --- | --- | --- | --- | --- |
| 5 hours | -13.2 | -4.0 | -4.1 | -4.4 |
| 6 hours | -5.6 | -1.4 | -1.4 | -1.7 |
| 8 hours | +4.1 | +0.1 | -0.1 | +0.4 |

I know the true effect because I generated the data. That is the reason for using synthetic data here: with real students nobody could say which method was right.

## Two things I found useful

- **More variables can make the answer worse.** Adding "alertness" to the model makes the effect of sleep disappear, because alertness is how sleep helps in the first place.
- **One missing variable is enough to be wrong.** Without stress, job hours or earlier grades the estimate goes from 4 points to around 7.

## Files

- [analysis.ipynb](analysis.ipynb): Python, with a prediction for a single student at the end
- [analysis_r.ipynb](analysis_r.ipynb): the same question in R with a smooth curve (`mgcv`)
- `make_data.py`: creates `data/students.csv`

For Python: `pip install -r requirements.txt`. For R: `install.packages(c("mgcv", "ggplot2", "IRkernel"))`, then `IRkernel::installspec()` so Jupyter can find R.
