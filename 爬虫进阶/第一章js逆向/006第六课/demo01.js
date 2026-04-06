
function getEncData(pageNo,cursor,offset) {
    const CryptoJS = require("crypto-js");
    function b(a, b) {
        var c = CryptoJS.enc.Utf8.parse(b)
            , d = CryptoJS.enc.Utf8.parse("0102030405060708")
            , e = CryptoJS.enc.Utf8.parse(a)
            , f = CryptoJS.AES.encrypt(e, c, {
                iv: d,
                mode: CryptoJS.mode.CBC
            });
        return f.toString()
    }

    function EncData(s_data) {
        let h = {}
        let result_enc1 = b(s_data, '0CoJUm6Qyw8W8jud')
        h.params = b(result_enc1, 'abcdefghijklmnop')
        h.encSecKey = 'd15a1683c992095d0c234c19966605c5c5964911268bbeda8cb8d08d834913e59d53b32358903a121b5fca784c1f5ae44951fd02524df58ecc98e52cc7cf8689b42c2e93ddf05b0592512d87f5960467e2f086c018849d76014d323500e30f13ef4cafbb0cf5a66731a3f1776c75ca35d0062dac70a3e33245afabcf47938487'
        return h;
    }
    
    let data = `{"rid":"A_PL_0_577991289",
            "threadId":"A_PL_0_577991289",
            "pageNo":"${pageNo}",
            "pageSize":"20",
            "cursor":"${cursor}",
            "offset":"${offset}",
            "orderType":"0",
            "csrf_token":""}`
    
    console.log(data);
    console.log(EncData(data));
    return EncData(data);
}

// restult = getEncData();
// console.log(restult);
getEncData(1,0,0);
module.exports = { getEncData };