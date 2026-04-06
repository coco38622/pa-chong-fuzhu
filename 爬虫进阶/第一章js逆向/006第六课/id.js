// function d(d, e, f, g) {
//         var h = {}
//           , i = a(16);
//         return h.encText = b(d, g),
//         h.encText = b(h.encText, i),
//         h.encSecKey = c(i, e, f),
//         h
//     }

// // h = {
// //     encText: xxxxx,
// //     encSecKey: xxxxx
// // }
// h.encText = b(h.encText, i),
//引入crypto-js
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

function EncData(s_data){
    let h = {}
    let result_enc1 = b(s_data,'0CoJUm6Qyw8W8jud')
    h.params = b(result_enc1,'abcdefghijklmnop')
    h.encSecKey = 'd15a1683c992095d0c234c19966605c5c5964911268bbeda8cb8d08d834913e59d53b32358903a121b5fca784c1f5ae44951fd02524df58ecc98e52cc7cf8689b42c2e93ddf05b0592512d87f5960467e2f086c018849d76014d323500e30f13ef4cafbb0cf5a66731a3f1776c75ca35d0062dac70a3e33245afabcf47938487'
    return h;
}    
const cursor = Date.now().toString();
let data =`{"rid":"A_PL_0_577991289",
            "threadId":"A_PL_0_577991289",
            "pageNo":"8",
            "pageSize":"20",
            "cursor":"${cursor}",
            "offset":"0",
            "orderType":"0",
            "csrf_token":""}`
// let data ='{"rid":"A_PL_0_577991289","threadId":"A_PL_0_577991289","pageNo":"1","pageSize":"20","cursor":"1485165719110","offset":"40","orderType":"0","csrf_token":""}'  
console.log(EncData(data));
console.log(data);

          

//cursor offset
/*
'{"rid":"A_PL_0_577991289","threadId":"A_PL_0_577991289","pageNo":"338","pageSize":"20","cursor":"1485050880059","offset":"20","orderType":"0","csrf_token":""}
'{"rid":"A_PL_0_577991289","threadId":"A_PL_0_577991289","pageNo":"337","pageSize":"20","cursor":"1485165719110","offset":"0","orderType":"0","csrf_token":""}'
{"rid":"A_PL_0_577991289","threadId":"A_PL_0_577991289","pageNo":"8","pageSize":"20","cursor":"1743585622575","offset":"120","orderType":"1","csrf_token":""}
{"rid":"A_PL_0_577991289","threadId":"A_PL_0_577991289","pageNo":"8","pageSize":"20","cursor":"1748108042075","offset":"0","orderType":"0","csrf_token":""}



*/ 