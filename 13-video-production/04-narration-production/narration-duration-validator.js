(function(g){
function durationCheck(seconds, max){return Number.isFinite(seconds)&&seconds>0&&seconds<=max+1e-9;}
g.NarrationDuration={durationCheck}; if(typeof module!=="undefined")module.exports=g.NarrationDuration;
})(globalThis);
