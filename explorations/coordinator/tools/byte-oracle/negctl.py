# negctl.py SRC_JAR DST_JAR: copy SRC_JAR to DST_JAR with one bit flipped in its first class entry's last byte
import sys, zipfile
src, dst = sys.argv[1], sys.argv[2]
with zipfile.ZipFile(src) as zi, zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as zo:
    flipped = None
    for info in zi.infolist():
        data = zi.read(info.filename)
        if flipped is None and info.filename.endswith('.class'):
            data = data[:-1] + bytes([data[-1] ^ 1]); flipped = info.filename
        zo.writestr(info, data)
print('flipped one bit in', flipped)
