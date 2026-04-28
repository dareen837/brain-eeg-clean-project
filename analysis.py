import mne

raw = mne.io.read_raw_fif(
    "run-01_meg.fif",
    preload=True
)
print(raw)

raw.filter(1, 40)

raw.plot()
