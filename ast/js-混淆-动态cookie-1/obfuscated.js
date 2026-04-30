vO={};

vO.nnvtg = function (p948) {
    return p948();// 返回参数执行结果
};


vO.CrRsH = function (p333, p334) {
    return p333 + p334;
};


var vVO = vO;
let a1 = vVO.nnvtg(f13);
let a2 = vVO.CrRsH(1,2);
function f26(p1143, p1144) {
var vO22 = {
    QGuMJ: vVO.rbsjo
};
vO22.WOTVy = function (p1145, p1146) {
    return p1145 - p1146;
};
vO22.EttZt = function (p1147, p1148) {
    return p1147 >> p1148;
};
vO22.kmwTH = function (p1149, p1150) {
    return p1149 < p1150;
};
vO22.wGnzS = function (p1151, p1152) {
    return p1151 * p1152;
};
vO22.dcyqi = function (p1153, p1154) {
    return p1153 << p1154;
};
vO22.WHHSF = function (p1155, p1156) {
    return p1155 & p1156;
};
vO22.gNYyf = function (p1157, p1158) {
    return p1157 / p1158;
};
vO22.lBKDd = function (p1159, p1160) {
    return p1159 % p1160;
};
var vVO22 = vO22;
if (vVO.yvMRq === vVO.yvMRq) {
    return 1777274851100;
} else {
    var v74 = vVO22.QGuMJ.split("|");
    var vLN012 = 0;
    while (true) {
    switch (v74[vLN012++]) {
        case "0":
        var v75;
        var vA4 = [];
        continue;
        case "1":
        vA4[vVO22.WOTVy(vVO22.EttZt(p1143.length, 2), 1)] = undefined;
        v75 = 0;
        for (; vVO22.kmwTH(v75, vA4.length); v75 += 1) {
            vA4[v75] = 0;
        }
        continue;
        case "2":
        return vA4;
        case "3":
        var v76 = vVO22.wGnzS(8, p1143.length);
        continue;
        case "4":
        for (v75 = 0; vVO22.kmwTH(v75, v76); v75 += 8) {
            vA4[vVO22.EttZt(v75, 5)] |= vVO22.dcyqi(vVO22.WHHSF(255, p1143.charCodeAt(vVO22.gNYyf(v75, 8))), vVO22.lBKDd(v75, 32));
        }
        continue;
    }
    break;
    }
}
}