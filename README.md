# DHIS2 Reporting Status Script

## Steps to Run the Script

1. **Clone the repository**
   ```bash
   git clone https://github.com/deadex-ng/dhis2-reports-status.git
   cd dhis2-reports-status
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install required modules**
   ```bash
   pip install -r requirements.txt
   ```
   Make sure you also install this module
   ```bash
   pip install git+https://github.com/deadex-ng/dhis2py.git
   ```


5. **Run the script**
   ```bash
   python main.py
   ```

6. **Open the generated Excel file in Power BI**
   - Import the Excel file into Power BI
   - Refresh the dashboard to update data

---

## Adding New Datasets

To add a new dataset, get the dataset ID from DHIS2 and add it to the `dataset_ids` list in `main.py`:

```python
dataset_ids = [
    "mkD9UHGim8B", "B0UtGNECmZW", "B0UtGNECmZW", 
    "TZwgYAeQXxL", "q1Es3k3sZem", "hWDsGIjs16g",
    "aYZsjFwm4P9", "clFAnObeT24", "GzO4xPVk8pl", "zhGkS89Ju5r",
    "h4POFOPbISK", "fOiOJU7Vt2n", "JyCRZ1d9TLr", "ensHdPmqS5l", "JPOW1m0J9F2",
    "SibrDizn3Ha", "mLAtASimykI"
]
```

---

## Adding New Org Units

To add a new org unit, get the org unit ID and add it to the `org_units` list in `main.py`:

```python
org_units = [
    "pciHYsH4glX",
    "gA0WGnhCnYt", "GjNQ12Y2l0F", "cfzBcWqPOoy",
    "JKAFWLrwdji", "zq5yo5iRvsL", "NW5K84KJ4xp", "HxziIaDjatq",
    "I4Vox6oteWl", "Rmh4wKR794k", "jBJ1nrUXKIu", "y3FF95NnZzl",
    "NFqFeBSH2Re", "EiLdri7MySb"
]
```

---

## Extending the Period

To change or extend the period, edit the `periods` list:

```python
periods = [f"2025{month:02d}" for month in range(8, 10)]  # August - September 2025
```

Note: the second number in the `range` function is **exclusive**, meaning `range(8, 10)` includes months 8 and 9, but not 10.
