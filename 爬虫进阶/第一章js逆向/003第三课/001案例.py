import hashlib

def enc_md5(data):
    return hashlib.md5(data.encode('utf-8')).hexdigest()

if __name__ == '__main__':
    res = enc_md5('NVPh5oo715z5DIWAeQlhMDsWXXQV4hwtappid=1014bitrate=0callback=callback123clienttime=1747489334333clientver=1000dfid=1bmJja3EGUvS2M761P0rJyFcfilter=10inputtype=0iscorrection=1isfuzzy=0keyword=漠河舞厅mid=edf25d55374f2bddecb22b024076d17apage=1pagesize=30platform=WebFilterprivilege_filter=0srcappid=2919token=userid=0uuid=edf25d55374f2bddecb22b024076d17aNVPh5oo715z5DIWAeQlhMDsWXXQV4hwt')
    print(res)