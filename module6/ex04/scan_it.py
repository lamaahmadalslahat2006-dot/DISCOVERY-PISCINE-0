#!/usr/bin/env python3

import sys
import re

if len(sys.argv) == 3:
    keyword = sys.argv[1]
    text = sys.argv[2]

    result = re.findall(re.escape(keyword), text)

    if len(result) > 0:
        print(len(result))
    else:
        print("none")
else:
    print("none")
