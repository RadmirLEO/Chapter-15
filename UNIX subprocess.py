import subprocess

# ret = subprocess.getoutput('date')
# ret
#'Sun Mar 30 22:54:37 CDT 2014'

# ret = subprocess.check_output(['date', '-u'])
# ret
# b'Mon Mar 31 04:01:50 UTC 2014\n'

# ret = subprocess.getstatusoutput('date')
# ret  
# (0, 'Sat Jan 18 21:36:23 CST 2014')

# >>> ret = subprocess.call('date')
# Sat Jan 18 21:33:11 CST 2014
# >>> ret
# 0

# >>> ret = subprocess.call('date -u', shell=True)
# Tue Jan 21 04:40:04 UTC 2014

# >>> ret = subprocess.call(['date', '-u'])
# Tue Jan 21 04:41:59 UTC 2014

