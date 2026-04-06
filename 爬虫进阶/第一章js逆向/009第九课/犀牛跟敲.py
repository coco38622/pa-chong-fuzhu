import hashlib

def sig(data):
    _p =  "W5D80NFZHAYB8EUI2T649RT2MNRMVE2O"
    data += _p
    return hashlib.md5(data.encode("utf-8")).hexdigest().upper()
    
if __name__ == '__main__':
    print(sig("LBcrSlQrNHhyYzUjTCAmPRB4FFhQPz1Gb3RqMA=="))