 var _keyStr = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/="
              , _p = "W5D80NFZHAYB8EUI2T649RT2MNRMVE2O";

function e1(e) {
                if (null == e)
                    return null;
                for (var t, n, r, o, i, a, u, c = "", l = 0; l < e.length; )
                    o = (t = e.charCodeAt(l++)) >> 2,
                    i = (3 & t) << 4 | (n = e.charCodeAt(l++)) >> 4,
                    a = (15 & n) << 2 | (r = e.charCodeAt(l++)) >> 6,
                    u = 63 & r,
                    isNaN(n) ? a = u = 64 : isNaN(r) && (u = 64),
                    c = c + _keyStr.charAt(o) + _keyStr.charAt(i) + _keyStr.charAt(a) + _keyStr.charAt(u);
                return c
            }
 function e2(e) {
                if (null == (e = _u_e(e)))
                    return null;
                for (var t = "", n = 0; n < e.length; n++) {
                    var r = _p.charCodeAt(n % _p.length);
                    t += String.fromCharCode(e.charCodeAt(n) ^ r)
                }
                return t
            }

function _u_e(e) {
                if (null == e)
                    return null;
                e = e.replace(/\r\n/g, "\n");
                for (var t = "", n = 0; n < e.length; n++) {
                    var r = e.charCodeAt(n);
                    r < 128 ? t += String.fromCharCode(r) : r > 127 && r < 2048 ? (t += String.fromCharCode(r >> 6 | 192),
                    t += String.fromCharCode(63 & r | 128)) : (t += String.fromCharCode(r >> 12 | 224),
                    t += String.fromCharCode(r >> 6 & 63 | 128),
                    t += String.fromCharCode(63 & r | 128))
                }
                return t
            }
            
function EncPayload(){
    let data = {
    "order": "latest",
    "limit": 8
}
    console.log(JSON.stringify(data))
    let result = e1(e2(JSON.stringify(data)))
    console.log(result)
}
// EncPayload()
 function d1(e) {
                var t, n, r, o, i, a, u = "", c = 0;
                for (e = e.replace(/[^A-Za-z0-9\+\/\=]/g, ""); c < e.length; )
                    t = _keyStr.indexOf(e.charAt(c++)) << 2 | (o = _keyStr.indexOf(e.charAt(c++))) >> 4,
                    n = (15 & o) << 4 | (i = _keyStr.indexOf(e.charAt(c++))) >> 2,
                    r = (3 & i) << 6 | (a = _keyStr.indexOf(e.charAt(c++))),
                    u += String.fromCharCode(t),
                    64 != i && (u += String.fromCharCode(n)),
                    64 != a && (u += String.fromCharCode(r));
                return u
            }
function _u_d(e) {
                for (var t = "", n = 0, r = 0, o = 0, i = 0; n < e.length; )
                    (r = e.charCodeAt(n)) < 128 ? (t += String.fromCharCode(r),
                    n++) : r > 191 && r < 224 ? (o = e.charCodeAt(n + 1),
                    t += String.fromCharCode((31 & r) << 6 | 63 & o),
                    n += 2) : (o = e.charCodeAt(n + 1),
                    i = e.charCodeAt(n + 2),
                    t += String.fromCharCode((15 & r) << 12 | (63 & o) << 6 | 63 & i),
                    n += 3);
                return t
            }

function d2(e) {
                for (var t = "", n = 0; n < e.length; n++) {
                    var r = _p.charCodeAt(n % _p.length);
                    t += String.fromCharCode(e.charCodeAt(n) ^ r)
                }
                return t = _u_d(t)
            }

function Decdata(data){
    return d2(d1(data))
}
s ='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'
res = Decdata(s)
console.log(res)