const CryptoJS = require('crypto-js');

function encryptByDES(t, e) {
            var a = CryptoJS.enc.Utf8.parse(e);
            try {
                var s = CryptoJS.DES.encrypt(String(t), a, {
                    mode: CryptoJS.mode.ECB,
                    padding: CryptoJS.pad.Pkcs7
                })
            } catch (t) {
                console.log(t)
            }
            return s.toString()
        }
DESkey = "e9284d45-cf2a-4e46-9367-f122413ca6b0";
password = "12345678";
var encrypted = encryptByDES(password, DESkey);
console.log(encrypted); 
//YUpBXhfeJqLLcH8puxTZ2Q==
//YUpBXhfeJqLLcH8puxTZ2Q==