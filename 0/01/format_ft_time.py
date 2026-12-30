import time
import datetime

seconds = time.time()
today = datetime.datetime.now()

print(f"Seconds since January 1, 1970: {seconds:,.4f} "
      f"or {seconds:.2e} in scientific notation")
print(today.strftime("%b %d %Y"))
