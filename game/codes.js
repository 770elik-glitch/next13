// קודים: שם פרטי + שם משפחה בלי רווח (מוצפן). NAMES = השם שיוצג במשחק
window.NEXT13_CODES=["86e4011e0594ddde7a9ffe5ab0c0ad4adba9d15c202ab9a0e9ea911473a8d3c2", "57b53f7b4cc06141c0971e3e2d62269ecff05823c18d146a406b44705891206b", "bb89ce260f4089b5ce8d52dfa8619b6d48966f359834de0adf5bd4bacb57108d", "45be21c7f1fc57359260f742a1f34ef0e2403512b86e47144154c43396b085d5"];
window.NEXT13_NAMES={"86e4011e0594ddde7a9ffe5ab0c0ad4adba9d15c202ab9a0e9ea911473a8d3c2": "רפאל", "57b53f7b4cc06141c0971e3e2d62269ecff05823c18d146a406b44705891206b": "נעם", "bb89ce260f4089b5ce8d52dfa8619b6d48966f359834de0adf5bd4bacb57108d": "עומר", "45be21c7f1fc57359260f742a1f34ef0e2403512b86e47144154c43396b085d5": "עומר"};
window.NEXT13_ADMIN="a6f50df958d30a02f2d30432b35e87910f71c6c5fd7899d0541987fe96f684ad";

// כל שחקן שומר התקדמות משלו, גם כשכמה תלמידים משחקים על אותו מכשיר
(function(){try{var S=Storage.prototype,g=S.getItem,st=S.setItem,rm=S.removeItem,LS=window.localStorage,
G={"next13-access":1,"next13-guest-used":1,"next13-legacy-owner":1,"next13-srv":1,"next13-srv-admin":1};
function uid(){var a=g.call(LS,"next13-access");return(a&&a!=="guest")?a.slice(0,16):null}
function pre(k){if(typeof k!=="string"||k.indexOf("next13-")!==0||G[k]||k.indexOf("next13-u-")===0)return k;var u=uid();return u?"next13-u-"+u+"-"+k.slice(7):k}
var u=uid();if(!g.call(LS,"next13-legacy-owner")){if(!u)st.call(LS,"next13-legacy-owner","none");else{for(var i=0;i<LS.length;i++){var k=LS.key(i);if(k&&k.indexOf("next13-")===0&&!G[k]&&k.indexOf("next13-u-")!==0){var nk="next13-u-"+u+"-"+k.slice(7);if(g.call(LS,nk)===null)st.call(LS,nk,g.call(LS,k))}}st.call(LS,"next13-legacy-owner",u)}}
S.getItem=function(k){return g.call(this,this===LS?pre(k):k)};S.setItem=function(k,v){return st.call(this,this===LS?pre(k):k,v)};S.removeItem=function(k){return rm.call(this,this===LS?pre(k):k)}}catch(e){}})();
