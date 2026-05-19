# 'import' dotted_as_names
import sys
import time, sys
lazy import sys
lazy import time as t, sys
# 'from' dotted_name 'import' ('*' | '(' import_as_names ')' | import_as_names)
from time import time
from time import (time)
from sys import path, argv
from sys import (path, argv)
from sys import (path, argv,)
from sys import *
lazy from time import time
lazy from .time import time
lazy from sys import *


from a import (b, )
from . import a
from .a import b
from ... import a
from ...a import b
from .... import a
from ...... import a
