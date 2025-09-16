
// 由于还有其他参数，那么目前这个代码到这里
const rsaModulus = 'd3bcef1f00424f3261c89323fa8cdfa12bbac400d9fe8bb627e8d27a44bd5d59dce559135d678a8143beb5b8d7056c4e1f89c4e1f152470625b7b41944a97f02da6f605a49a93ec6eb9cbaf2e7ac2b26a354ce69eb265953d2c29e395d6d8c1cdb688978551aa0f7521f290035fad381178da0bea8f9e6adce39020f513133fb'

var a = function(e) {
	var t = new T.default;
	t.setPublic(rsaModulus, 10001);
	return t.encrypt(e);
}

a("123456");



