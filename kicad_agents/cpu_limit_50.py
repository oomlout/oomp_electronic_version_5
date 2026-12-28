"""Run one process tree inside a Windows job with a 50% aggregate CPU cap."""
import ctypes
from ctypes import wintypes
import subprocess
import sys

kernel = ctypes.WinDLL('kernel32', use_last_error=True)
kernel.CreateJobObjectW.argtypes = [ctypes.c_void_p, wintypes.LPCWSTR]
kernel.CreateJobObjectW.restype = wintypes.HANDLE
kernel.SetInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
kernel.SetInformationJobObject.restype = wintypes.BOOL
kernel.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
kernel.AssignProcessToJobObject.restype = wintypes.BOOL
kernel.GetCurrentProcess.restype = wintypes.HANDLE
class CpuLimit(ctypes.Structure):
    _fields_ = [('flags', wintypes.DWORD), ('rate', wintypes.DWORD)]
job = kernel.CreateJobObjectW(None, None)
if not job:
    raise ctypes.WinError(ctypes.get_last_error())
limit = CpuLimit(0x1 | 0x4, 5000)
if not kernel.SetInformationJobObject(job, 15, ctypes.byref(limit), ctypes.sizeof(limit)):
    raise ctypes.WinError(ctypes.get_last_error())
if not kernel.AssignProcessToJobObject(job, kernel.GetCurrentProcess()):
    raise ctypes.WinError(ctypes.get_last_error())
if len(sys.argv) < 2:
    raise SystemExit('Supply a command')
print('Windows job CPU hard cap: 50% aggregate, including child processes', flush=True)
raise SystemExit(subprocess.call(sys.argv[1:]))
