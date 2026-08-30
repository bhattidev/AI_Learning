import matplotlib.pyplot as plt

ypoints = [3, 8, 1, 10]

# Line Syle

# Use a dotted line:
plt.plot(ypoints, linestyle='dotted')


# Use a dashed line:
plt.plot(ypoints, ls='dashed')



plt.show()



# Shorter Syntax
# linestyle as ls.
# dotted  as :.
# dashed  as --.

# 'solid' (default)	'-'	
# 'dotted'	':'	
# 'dashed'	'--'	
# 'dashdot'	'-.'	
# 'None'	'' or ' '