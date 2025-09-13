# SolarMonitor
Basic solar monitoring tool utilising [mpp-solar](https://github.com/jblance/mpp-solar/) to record data over time from MPP Solar devices.  
  
To get started, you will need to install mpp-solar (I would suggest installing it in a venv, eg. `python -m venv .venv && ./.venv/bin/python -m pip install -r requirements.txt`)
You will then need to copy config.example.py to config.py and update the values as needed.
For more info about the device path, see the mpp-solar docs.
Once setup, simply run `python main.py` to start recording data. You do not need to create the DB file yourself, the program will automatically create & initialise the DB file if config.SQLITE_DB_PATH doesn't point to an existing DB.
