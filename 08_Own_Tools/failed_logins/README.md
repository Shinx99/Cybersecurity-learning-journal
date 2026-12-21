# failed_logins

Counts failed SSH logins per IP from a log file on **your own machine**.

```bash
sudo python3 failed_logins.py /var/log/auth.log -n 10
```

Ideas to extend: JSON output, time windows, GeoIP, tests with `pytest`.
