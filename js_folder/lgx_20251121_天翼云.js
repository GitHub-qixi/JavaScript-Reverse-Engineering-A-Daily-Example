let nnn;
!function(e) {
    var n = {}
    function f(t) {
        if (n[t])
            return n[t].exports;
        var r = n[t] = {
            i: t,
            l: !1,
            exports: {}
        };
        return e[t].call(r.exports, r, r.exports, f),
        r.l = !0,
        r.exports
    }
    nnn = f;
}({a9f7: function(e, t, o) {
        "use strict";
        o("4d71")
    },
    aba2d: function(e, t, o) {
        "use strict";
        var r = function() {
            var e = this
              , t = e.$createElement
              , o = e._self._c || t;
            return e.showGoBackToRealBackBtn ? o("div", {
                staticClass: "nav-bar"
            }, [o("div", {
                staticClass: "back-left",
                on: {
                    click: e.backToRealAuthCbkUrl
                }
            }, [o("img", {
                staticClass: "back-img",
                attrs: {
                    src: e.returnIcon
                }
            }), o("span", [e._v("返回")])])]) : e._e()
        }
          , i = []
          , n = (o("a481"),
        o("a78e"))
          , a = o.n(n)
          , s = {
            props: {},
            data: function() {
                return {
                    returnIcon: o("b6bc")
                }
            },
            computed: {
                showGoBackToRealBackBtn: function() {
                    return this.$route.query.showBackBtn && a.a.get("realAuthCbkUrl")
                }
            },
            methods: {
                backToRealAuthCbkUrl: function() {
                    var e = a.a.get("realAuthCbkUrl");
                    e && (a.a.remove("realAuthCbkUrl"),
                    window.location.replace(e))
                }
            }
        }
          , c = s
          , l = (o("a9f7"),
        o("2877"))
          , u = Object(l["a"])(c, r, i, !1, null, null, null);
        t["a"] = u.exports
    },
    b6bc: function(e, t) {
        e.exports = "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABwAAAAcCAYAAAByDd+UAAAACXBIWXMAAAsTAAALEwEAmpwYAAAE7mlUWHRYTUw6Y29tLmFkb2JlLnhtcAAAAAAAPD94cGFja2V0IGJlZ2luPSLvu78iIGlkPSJXNU0wTXBDZWhpSHpyZVN6TlRjemtjOWQiPz4gPHg6eG1wbWV0YSB4bWxuczp4PSJhZG9iZTpuczptZXRhLyIgeDp4bXB0az0iQWRvYmUgWE1QIENvcmUgNy4xLWMwMDAgNzkuOWNjYzRkZSwgMjAyMi8wMy8xNC0xMToyNjoxOSAgICAgICAgIj4gPHJkZjpSREYgeG1sbnM6cmRmPSJodHRwOi8vd3d3LnczLm9yZy8xOTk5LzAyLzIyLXJkZi1zeW50YXgtbnMjIj4gPHJkZjpEZXNjcmlwdGlvbiByZGY6YWJvdXQ9IiIgeG1sbnM6eG1wPSJodHRwOi8vbnMuYWRvYmUuY29tL3hhcC8xLjAvIiB4bWxuczpkYz0iaHR0cDovL3B1cmwub3JnL2RjL2VsZW1lbnRzLzEuMS8iIHhtbG5zOnBob3Rvc2hvcD0iaHR0cDovL25zLmFkb2JlLmNvbS9waG90b3Nob3AvMS4wLyIgeG1sbnM6eG1wTU09Imh0dHA6Ly9ucy5hZG9iZS5jb20veGFwLzEuMC9tbS8iIHhtbG5zOnN0RXZ0PSJodHRwOi8vbnMuYWRvYmUuY29tL3hhcC8xLjAvc1R5cGUvUmVzb3VyY2VFdmVudCMiIHhtcDpDcmVhdG9yVG9vbD0iQWRvYmUgUGhvdG9zaG9wIDIzLjMgKFdpbmRvd3MpIiB4bXA6Q3JlYXRlRGF0ZT0iMjAyMi0wNi0yM1QxNTo0NDoyNyswODowMCIgeG1wOk1vZGlmeURhdGU9IjIwMjItMDYtMjNUMTU6NDg6MzgrMDg6MDAiIHhtcDpNZXRhZGF0YURhdGU9IjIwMjItMDYtMjNUMTU6NDg6MzgrMDg6MDAiIGRjOmZvcm1hdD0iaW1hZ2UvcG5nIiBwaG90b3Nob3A6Q29sb3JNb2RlPSIzIiB4bXBNTTpJbnN0YW5jZUlEPSJ4bXAuaWlkOjBiY2VlYWIxLTI2NzQtNDU0My04NWM4LTE3Y2U1NWYxYmMwOCIgeG1wTU06RG9jdW1lbnRJRD0ieG1wLmRpZDowYmNlZWFiMS0yNjc0LTQ1NDMtODVjOC0xN2NlNTVmMWJjMDgiIHhtcE1NOk9yaWdpbmFsRG9jdW1lbnRJRD0ieG1wLmRpZDowYmNlZWFiMS0yNjc0LTQ1NDMtODVjOC0xN2NlNTVmMWJjMDgiPiA8eG1wTU06SGlzdG9yeT4gPHJkZjpTZXE+IDxyZGY6bGkgc3RFdnQ6YWN0aW9uPSJjcmVhdGVkIiBzdEV2dDppbnN0YW5jZUlEPSJ4bXAuaWlkOjBiY2VlYWIxLTI2NzQtNDU0My04NWM4LTE3Y2U1NWYxYmMwOCIgc3RFdnQ6d2hlbj0iMjAyMi0wNi0yM1QxNTo0NDoyNyswODowMCIgc3RFdnQ6c29mdHdhcmVBZ2VudD0iQWRvYmUgUGhvdG9zaG9wIDIzLjMgKFdpbmRvd3MpIi8+IDwvcmRmOlNlcT4gPC94bXBNTTpIaXN0b3J5PiA8L3JkZjpEZXNjcmlwdGlvbj4gPC9yZGY6UkRGPiA8L3g6eG1wbWV0YT4gPD94cGFja2V0IGVuZD0iciI/Pi7MEfgAAAJ4SURBVEiJtZbPa9NgGMe/T7qmGUyICIp3EQ/i0ZtgN611gjKUDixLCDMt+AeJbTZKB1UWZU4PQxiuB1FEEUGGiPM2PChKKk5IttKvBzsZsqRp0z3Hl+/zfnjf56eQxH4mIvueh1mtVtPa7XZRVdVlwzB+hOlG+ro1Ara9vf0YQC4IAgWAE6ZVksJWVlYyOzs7SwByIvJc07R7UXpJ8qWu66qe5y0BuCIiL3Vdv1QoFLbC7gQSvLBSqaRbrdaDLuxVKpXKFwqFrV5+AwGbzeaIiCySvCoib0jmZ2dnf8Xx7Ttpms3myMbGxn2SUyLyNp1O5yzL+hnXv68Yuq6b8jyvAWAawLuxsbGJYrHo/a8bSgxJKq1Wqw5gWkTea5p2cT9YL4sFJKk4jlMjWQSwTnLCNM3Q4o6ynjEkKdVqdQ6AAeDD6OjohGEY3weBAT1e2IVVAVgAPiqKMm4YxrdBYZFAkuI4zh0At0TkE4Bx27a/JoEBEVnqOM51kg9F5HMmkzlvmuaXuJceSKcZ1EKBtm0vichdkieCIFirVCrHDxQoIrRt+zaAOZInAaw5jnPswIC70FKpVAJQA3Cq0+msLSwsHE0CjNXa9hS+AWAdQLZcLofWYuKkEZGObduWiDQAnBaRZ/V6/Ugc34GAu1Bd100AiyTP+L6/2mg0DvcL7Hvi7xlPN7rj6YJlWa29mqgvHWjF6ELd7kx8TTJXLpf/zcShF342m22TnBaRJyTPisjT+fn5Q3F8h7lEvdB1Pd9riUoEBP6uiZubm8sA8t018fLMzMzvMH3iXjo5ORmoqjolIqskz/m+fzNKP5TmbVmWr+v6NQA2yUdR2j9upDv8uXh1RQAAAABJRU5ErkJggg=="
    },
    d822: function(e, t, o) {
        "use strict";
        var r = function() {
            var e = this
              , t = e.$createElement
              , o = e._self._c || t;
            return o("div", {
                directives: [{
                    name: "show",
                    rawName: "v-show",
                    value: e.visible,
                    expression: "visible"
                }],
                staticClass: "modal-wrapper"
            }, [o("transition", {
                attrs: {
                    name: "scale"
                }
            }, [o("div", {
                directives: [{
                    name: "show",
                    rawName: "v-show",
                    value: e.visible,
                    expression: "visible"
                }],
                staticClass: "modal"
            }, [o("div", {
                staticClass: "modal-title"
            }, [o("span"), o("span", {
                staticClass: "title"
            }, [e._v("帐号检测异常")]), o("i", {
                staticClass: "iconfont icon-close",
                on: {
                    click: e.closeModal
                }
            })]), o("div", {
                staticClass: "modal-body"
            }, [o("span", [e._v(e._s(e.tip) + "（倒计时" + e._s(e.remainSecond) + "秒）")])]), o("div", {
                staticClass: "modal-line"
            }), o("div", {
                staticClass: "modal-footer"
            }, [o("div", {
                staticClass: "btn confirm-btn",
                on: {
                    click: e.confirm
                }
            }, [e._v(e._s(e.confirmBtn))])])])])], 1)
        }
          , i = []
          , n = (o("8e6e"),
        o("ac6a"),
        o("cadf"),
        o("456d"),
        o("bd86"));
        function a(e, t) {
            var o = Object.keys(e);
            if (Object.getOwnPropertySymbols) {
                var r = Object.getOwnPropertySymbols(e);
                t && (r = r.filter((function(t) {
                    return Object.getOwnPropertyDescriptor(e, t).enumerable
                }
                ))),
                o.push.apply(o, r)
            }
            return o
        }
        function s(e) {
            for (var t = 1; t < arguments.length; t++) {
                var o = null != arguments[t] ? arguments[t] : {};
                t % 2 ? a(Object(o), !0).forEach((function(t) {
                    Object(n["a"])(e, t, o[t])
                }
                )) : Object.getOwnPropertyDescriptors ? Object.defineProperties(e, Object.getOwnPropertyDescriptors(o)) : a(Object(o)).forEach((function(t) {
                    Object.defineProperty(e, t, Object.getOwnPropertyDescriptor(o, t))
                }
                ))
            }
            return e
        }
        var c = {
            name: "re-auth-modal",
            data: function() {
                return {
                    visible: !1,
                    statusCode: 0,
                    account: "",
                    tip: "",
                    returnIcon: o("b6bc"),
                    remainSecond: 5,
                    confirmBtn: "",
                    countdown: {
                        timer: "",
                        time: 5,
                        interval: 1e3
                    }
                }
            },
            methods: {
                show: function(e, t, o, r) {
                    switch (this.visible = !0,
                    this.statusCode = e,
                    this.account = t,
                    this.userId = o,
                    this.needBinding = r,
                    e) {
                    case 1e4:
                    case 10001:
                        this.tip = "系统监测到您的账号有异常。 即将进入密码重置流程",
                        this.confirmBtn = "前往重置";
                        break;
                    case 10002:
                    case 10003:
                    case 10004:
                        return this.tip = "即将进入二次登录认证流程",
                        this.confirmBtn = "前往验证",
                        void this.confirm();
                    default:
                        this.tip = ""
                    }
                    this.timer(this.countdown.time)
                },
                timer: function(e) {
                    var t = this;
                    t.remainSecond = e,
                    t.countdown.timer && clearTimeout(t.countdown.timer),
                    t.countdown.timer = setTimeout((function() {
                        0 === e ? (clearTimeout(t.countdown.timer),
                        t.confirm()) : (--e,
                        t.timer(e))
                    }
                    ), t.countdown.interval)
                },
                confirm: function() {
                    this.closeModal();
                    var e = s(s({}, this.$route.query), {}, {
                        statusCode: this.statusCode,
                        userId: this.userId,
                        needBinding: this.needBinding
                    });
                    switch (this.statusCode) {
                    case 1e4:
                    case 10001:
                        this.$router.push({
                            path: "/auth/reset",
                            query: e
                        });
                        break;
                    case 10002:
                    case 10003:
                    case 10004:
                        this.$router.push({
                            path: "/auth/secondAuth",
                            query: e
                        });
                        break;
                    default:
                        this.toast("该状态码：" + this.statusCode + " 不存在")
                    }
                },
                closeModal: function() {
                    this.countdown.timer && clearTimeout(this.countdown.timer),
                    this.visible = !1
                }
            }
        }
          , l = c
          , u = (o("dc29"),
        o("2877"))
          , d = Object(u["a"])(l, r, i, !1, null, null, null);
        t["a"] = d.exports
    },
    dc29: function(e, t, o) {
        "use strict";
        o("f79a")
    },
    ebb0: function(e, t, o) {
        "use strict";
        o.r(t);
        var r = function() {
            var e = this
              , t = e.$createElement
              , r = e._self._c || t;
            return r("div", {
                staticClass: "main"
            }, [r("auth-navbar"), r("div", {
                staticClass: "login-page"
            }, [r("header", [r("i", {
                staticClass: "iconfont icon-close",
                on: {
                    click: e.closeLoginPage
                }
            })]), r("main", [r("div", {
                directives: [{
                    name: "show",
                    rawName: "v-show",
                    value: e.notice.show,
                    expression: "notice.show"
                }],
                staticClass: "ad"
            }, [r("img", {
                staticClass: "icon",
                attrs: {
                    alt: "",
                    src: o("0b4f")
                }
            }), r("span", {
                staticClass: "text"
            }, [e._v(e._s(e.notice.tips))]), r("span", {
                directives: [{
                    name: "show",
                    rawName: "v-show",
                    value: e.notice.buttonName,
                    expression: "notice.buttonName"
                }],
                staticClass: "detail",
                on: {
                    click: e.openNotice
                }
            }, [e._v(e._s(e.notice.buttonName))])]), r("img", {
                staticClass: "logo",
                style: {
                    "margin-top": e.notice.show ? "30px" : "80px"
                },
                attrs: {
                    alt: "",
                    src: o("18c2")
                }
            }), r("div", {
                staticClass: "form"
            }, [r("div", {
                staticClass: "form-cell account"
            }, [r("div", {
                staticClass: "input-wrapper"
            }, [r("input", {
                directives: [{
                    name: "model",
                    rawName: "v-model",
                    value: e.form.account.value,
                    expression: "form.account.value"
                }],
                attrs: {
                    placeholder: e.form.account.placeholder,
                    type: "text"
                },
                domProps: {
                    value: e.form.account.value
                },
                on: {
                    blur: e.hideAssist,
                    focus: e.changeAccount,
                    input: [function(t) {
                        t.target.composing || e.$set(e.form.account, "value", t.target.value)
                    }
                    , e.changeAccount]
                }
            }), r("div", {
                directives: [{
                    name: "show",
                    rawName: "v-show",
                    value: e.assist.show && e.assist.list.length,
                    expression: "assist.show && assist.list.length"
                }],
                staticClass: "assist-wrapper"
            }, [r("ul", {
                staticClass: "emails-wrapper"
            }, e._l(e.assist.list, (function(t, o) {
                return r("li", {
                    key: o,
                    on: {
                        click: function(o) {
                            return e.handleSelectEmail(t)
                        }
                    }
                }, [e._v("\n                  " + e._s(e.getVal(e.form.account.value)) + e._s(t) + "\n                ")])
            }
            )), 0)]), e.isShowClearIcon ? r("i", {
                staticClass: "iconfont icon-reject",
                on: {
                    click: function(t) {
                        e.form.account.value = ""
                    }
                }
            }) : e._e()])]), r("div", {
                staticClass: "form-cell password"
            }, [r("div", {
                staticClass: "input-wrapper"
            }, ["checkbox" === e.form.password.type ? r("input", {
                directives: [{
                    name: "model",
                    rawName: "v-model",
                    value: e.form.password.value,
                    expression: "form.password.value"
                }],
                attrs: {
                    placeholder: e.form.password.placeholder,
                    type: "checkbox"
                },
                domProps: {
                    checked: Array.isArray(e.form.password.value) ? e._i(e.form.password.value, null) > -1 : e.form.password.value
                },
                on: {
                    change: function(t) {
                        var o = e.form.password.value
                          , r = t.target
                          , i = !!r.checked;
                        if (Array.isArray(o)) {
                            var n = null
                              , a = e._i(o, n);
                            r.checked ? a < 0 && e.$set(e.form.password, "value", o.concat([n])) : a > -1 && e.$set(e.form.password, "value", o.slice(0, a).concat(o.slice(a + 1)))
                        } else
                            e.$set(e.form.password, "value", i)
                    }
                }
            }) : "radio" === e.form.password.type ? r("input", {
                directives: [{
                    name: "model",
                    rawName: "v-model",
                    value: e.form.password.value,
                    expression: "form.password.value"
                }],
                attrs: {
                    placeholder: e.form.password.placeholder,
                    type: "radio"
                },
                domProps: {
                    checked: e._q(e.form.password.value, null)
                },
                on: {
                    change: function(t) {
                        return e.$set(e.form.password, "value", null)
                    }
                }
            }) : r("input", {
                directives: [{
                    name: "model",
                    rawName: "v-model",
                    value: e.form.password.value,
                    expression: "form.password.value"
                }],
                attrs: {
                    placeholder: e.form.password.placeholder,
                    type: e.form.password.type
                },
                domProps: {
                    value: e.form.password.value
                },
                on: {
                    input: function(t) {
                        t.target.composing || e.$set(e.form.password, "value", t.target.value)
                    }
                }
            }), "" !== e.form.password.value ? r("i", {
                staticClass: "iconfont icon-reject icon-x",
                on: {
                    click: function(t) {
                        e.form.password.value = ""
                    }
                }
            }) : e._e(), r("i", {
                staticClass: "iconfont",
                class: {
                    "icon-eye-close": e.isPasswordType,
                    "icon-eye-open": !e.isPasswordType
                },
                on: {
                    click: e.changePasswordInputType
                }
            })])]), r("div", {
                staticClass: "protocol"
            }, [r("span", {
                staticClass: "check",
                class: {
                    on: e.protocol.isAgree
                },
                on: {
                    click: function(t) {
                        e.protocol.isAgree = !e.protocol.isAgree
                    }
                }
            }), r("div", {
                staticClass: "word-wrapper"
            }, [e._v("\n            " + e._s(e.word.read) + "\n            "), r("a", {
                staticClass: "link",
                attrs: {
                    href: "javascript:void(0)"
                },
                on: {
                    click: function(t) {
                        return t.preventDefault(),
                        e.openProtocol(e.protocol.user)
                    }
                }
            }, [e._v("\n              " + e._s(e.protocol.user.name) + "\n            ")]), e._v("\n            " + e._s(e.word.and) + "\n            "), r("a", {
                staticClass: "link",
                attrs: {
                    href: "javascript:void(0)"
                },
                on: {
                    click: function(t) {
                        return t.preventDefault(),
                        e.openProtocol(e.protocol.cloud)
                    }
                }
            }, [e._v("\n              " + e._s(e.protocol.cloud.name) + "\n            ")])])]), r("button", {
                staticClass: "submit",
                on: {
                    click: e.login
                }
            }, [e._v("登录")])]), r("ul", {
                staticClass: "skip-list"
            }, e._l(e.skip.list, (function(t, o) {
                return r("li", {
                    key: o,
                    staticClass: "item",
                    on: {
                        click: function(o) {
                            return e.handleSkipItemClick(t)
                        }
                    }
                }, [e._v("\n          " + e._s(t.text) + "\n        ")])
            }
            )), 0), r("slide", [e.protocol.show ? r("protocol", {
                attrs: {
                    link: e.protocol.active.link
                },
                on: {
                    closeProtocol: function() {
                        return e.closeProtocol()
                    }
                }
            }) : e._e()], 1)], 1), e.openInWechat ? e._e() : r("footer", [e._m(0), r("div", {
                staticClass: "third-login"
            }, e._l(e.filterThirdLogin(e.thirdLogin), (function(t, o) {
                return r("i", {
                    key: o,
                    staticClass: "iconfont",
                    class: t.icon,
                    on: {
                        click: function(o) {
                            return e.handleThirdLoginClick(t)
                        }
                    }
                })
            }
            )), 0)])]), r("ReAuthDialog", {
                ref: "reAuthDialog"
            }), r("PicVerify", {
                ref: "picVerifyDialog",
                on: {
                    error: e.handleSendCodeError,
                    success: e.handleVerifySuccess
                }
            })], 1)
        }
          , i = [function() {
            var e = this
              , t = e.$createElement
              , o = e._self._c || t;
            return o("div", {
                staticClass: "title-wrapper"
            }, [o("span", {
                staticClass: "line"
            }), o("span", {
                staticClass: "title"
            }, [e._v("其他方式登录")]), o("span", {
                staticClass: "line"
            })])
        }
        ]
          , n = (o("8e6e"),
        o("b6ce"),
        o("5441"))
          , a = o.n(n)
          , s = (o("6762"),
        o("2fdb"),
        o("b54a"),
        o("456d"),
        o("ceaa"),
        o("b2fb"))
          , c = o.n(s)
          , l = (o("96cf"),
        o("3b8d"))
          , u = (o("ac6a"),
        o("cadf"),
        o("a481"),
        o("7f7f"),
        o("bd86"))
          , d = o("2f62")
          , p = o("aba2d")
          , h = o("a5a0")
          , f = o("99b3")
          , m = o("d822")
          , v = o("fee7")
          , w = o("7306")
          , b = o("7f6d")
          , g = o("4328")
          , A = o.n(g);
        function y(e, t) {
            var o = Object.keys(e);
            if (Object.getOwnPropertySymbols) {
                var r = Object.getOwnPropertySymbols(e);
                t && (r = r.filter((function(t) {
                    return Object.getOwnPropertyDescriptor(e, t).enumerable
                }
                ))),
                o.push.apply(o, r)
            }
            return o
        }
        function k(e) {
            for (var t = 1; t < arguments.length; t++) {
                var o = null != arguments[t] ? arguments[t] : {};
                t % 2 ? y(Object(o), !0).forEach((function(t) {
                    Object(u["a"])(e, t, o[t])
                }
                )) : Object.getOwnPropertyDescriptors ? Object.defineProperties(e, Object.getOwnPropertyDescriptors(o)) : y(Object(o)).forEach((function(t) {
                    Object.defineProperty(e, t, Object.getOwnPropertyDescriptor(o, t))
                }
                ))
            }
            return e
        }
        var j = {
            name: "login",
            inject: ["reload", "onProtocolModal"],
            components: {
                AuthNavbar: p["a"],
                Protocol: h["default"],
                Slide: f["default"],
                ReAuthDialog: m["a"],
                PicVerify: v["a"]
            },
            data: function() {
                return {
                    referrer: {},
                    assist: {
                        show: !1,
                        list: [],
                        emails: ["@163.com", "@126.com", "@sina.com", "@189.cn", "@139.com", "@qq.com", "@gmail.com", "@hotmail.com"]
                    },
                    form: {
                        account: {
                            value: "",
                            placeholder: "请输入天翼云账号",
                            rule: b["O"].email,
                            errorMsg: "请您输入正确的电子邮箱"
                        },
                        password: {
                            value: "",
                            placeholder: "请输入密码",
                            rule: "",
                            errorMsg: "请您输入正确的密码",
                            type: "password"
                        }
                    },
                    word: {
                        btnText: "注册",
                        read: "我已阅读并同意",
                        and: "与"
                    },
                    protocol: {
                        show: !1,
                        isAgree: !1,
                        active: {},
                        user: {
                            name: "天翼云用户协议",
                            link: "https://www.ctyun.cn/portal/protocol/10144340"
                        },
                        cloud: {
                            name: "中国电信天翼云隐私政策",
                            link: "https://www.ctyun.cn/portal/protocol/10139040"
                        }
                    },
                    skip: {
                        list: [{
                            text: "忘记密码",
                            link: "/auth/reset"
                        }, {
                            text: "免费注册",
                            link: "/auth/register"
                        }]
                    },
                    thirdLogin: {
                        qq: {
                            icon: "icon-qq",
                            key: "qq",
                            show: !Object(b["C"])()
                        }
                    },
                    notice: {
                        show: !1,
                        buttonName: "",
                        links: [],
                        title: "",
                        tips: ""
                    },
                    isNeedPicVerify: !1,
                    picVerifyParam: {}
                }
            },
            computed: k(k({
                isShowClearIcon: function() {
                    return this.form.account.value.length
                },
                isPasswordType: function() {
                    return "password" === this.form.password.type
                }
            }, Object(d["f"])("account", ["userInfo"])), {}, {
                openInWechat: function() {
                    return Object(b["C"])()
                }
            }),
            beforeRouteEnter: function(e, t, o) {
                o((function(e) {
                    e.referrer = t
                }
                ))
            },
            created: function() {
                this.handleQuery()
            },
            mounted: function() {
                this.handleAgent(),
                this.getNotice()
            },
            methods: {
                getNotice: function() {
                    var e = this;
                    Object(w["p"])().then((function(t) {
                        var o = t.data.list;
                        o && o.length > 0 && (e.notice.show = !0,
                        e.notice.tips = o[0].tips,
                        e.notice.buttonName = o[0].buttonName,
                        e.notice.links = JSON.parse(o[0].links || []))
                    }
                    ))
                },
                openNotice: function() {
                    if (this.notice.links && this.notice.links.length > 0) {
                        var e = this.notice.links[0].url;
                        this.notice.links.length > 1 && /wap/i.test(this.notice.links[1].clientType) && (e = this.notice.links[1].url),
                        window.open(e, "_self")
                    }
                },
                closeLoginPage: function() {
                    var e = this
                      , t = e.$route.query.redirect;
                    t && null !== e.referrer.name ? e.$router.go(-1) : e.$router.replace("/")
                },
                getVal: function(e) {
                    return -1 !== e.indexOf("@") ? e.substring(0, e.indexOf("@")) : e
                },
                handleSelectEmail: function(e) {
                    var t = this;
                    t.form.account.value = t.getVal(t.form.account.value) + e
                },
                changeAccount: function() {
                    var e = this
                      , t = e.form.account;
                    if ("" === t.value)
                        return e.assist.show = !1,
                        !1;
                    e.assist.show = !0;
                    var o = t.value.indexOf("@");
                    if (-1 === o)
                        e.assist.list = e.assist.emails;
                    else {
                        var r = t.value.substring(o, t.value.length);
                        e.assist.list = [],
                        e.assist.list = e.assist.emails.filter((function(e) {
                            return -1 !== e.indexOf(r)
                        }
                        ))
                    }
                },
                hideAssist: function() {
                    var e = this;
                    setTimeout((function() {
                        e.assist.show = !1
                    }
                    ), 0)
                },
                changePasswordInputType: function() {
                    var e = this;
                    e.form.password.type = e.isPasswordType ? "text" : "password"
                },
                checkForm: function() {
                    var e = this
                      , t = Object.values(e.form).every((function(t) {
                        return !(t.rule && !t.rule(t.value)) || (e.toast(t.errorMsg),
                        !1)
                    }
                    ));
                    return t
                },
                login: function() {
                    var e = Object(l["a"])(regeneratorRuntime.mark((function e() {
                        var t;
                        return regeneratorRuntime.wrap((function(e) {
                            while (1)
                                switch (e.prev = e.next) {
                                case 0:
                                    if (t = this,
                                    t.form.password.value) {
                                        e.next = 4;
                                        break
                                    }
                                    return t.toast("请您输入密码"),
                                    e.abrupt("return", !1);
                                case 4:
                                    if (!t.checkForm()) {
                                        e.next = 9;
                                        break
                                    }
                                    if (t.protocol.isAgree) {
                                        e.next = 8;
                                        break
                                    }
                                    return t.toast({
                                        message: "请先勾选同意中国电信天翼云用户协议和隐私政策",
                                        duration: 2e3
                                    }),
                                    e.abrupt("return", !1);
                                case 8:
                                    t.isNeedPicVerify ? this.openPicVerifyDialog() : this.doLogin();
                                case 9:
                                case "end":
                                    return e.stop()
                                }
                        }
                        ), e, this)
                    }
                    )));
                    function t() {
                        return e.apply(this, arguments)
                    }
                    return t
                }(),
                doLogin: function() {
                    var e = Object(l["a"])(regeneratorRuntime.mark((function e() {
                        var t, o, r, i, n, a, s, l;
                        return regeneratorRuntime.wrap((function(e) {
                            while (1)
                                switch (e.prev = e.next) {
                                case 0:
                                    return t = this,
                                    o = t.form,
                                    r = o.account,
                                    i = o.password,
                                    e.prev = 2,
                                    c.a.open({
                                        spinnerType: "fading-circle"
                                    }),
                                    n = this.isNeedPicVerify ? this.picVerifyParam : {},
                                    a = k({
                                        userName: Object(b["g"])(r.value),
                                        password: encodeURI(Object(b["c"])(i.value, Object(b["f"])(Object(b["g"])(r.value))))
                                    }, n),
                                    this.$route.query.redirectUrl && (a.redirectUrl = t.$route.query.redirectUrl),
                                    e.next = 9,
                                    Object(w["n"])(a);
                                case 9:
                                    if (s = e.sent,
                                    !s.data.redirectUrl) {
                                        e.next = 13;
                                        break
                                    }
                                    return window.location = s.data.redirectUrl,
                                    e.abrupt("return");
                                case 13:
                                    return e.next = 15,
                                    t.$store.dispatch("auth/login", s.data.userInfo);
                                case 15:
                                    return e.next = 17,
                                    t.onProtocolModal({
                                        cancelCallback: t.resetFormValue,
                                        confirmCallback: t.handleRedirect
                                    });
                                case 17:
                                    l = e.sent,
                                    l || t.handleRedirect(),
                                    e.next = 28;
                                    break;
                                case 21:
                                    if (e.prev = 21,
                                    e.t0 = e["catch"](2),
                                    !(+e.t0.code >= 1e4)) {
                                        e.next = 26;
                                        break
                                    }
                                    return t.$refs.reAuthDialog.show(+e.t0.code, t.form.account.value, e.t0.data),
                                    e.abrupt("return");
                                case 26:
                                    -990 === +e.t0.code && (this.isNeedPicVerify = !0),
                                    t.errorCallback(e.t0);
                                case 28:
                                    return e.prev = 28,
                                    c.a.close(),
                                    e.finish(28);
                                case 31:
                                case "end":
                                    return e.stop()
                                }
                        }
                        ), e, this, [[2, 21, 28, 31]])
                    }
                    )));
                    function t() {
                        return e.apply(this, arguments)
                    }
                    return t
                }(),
                resetFormValue: function() {
                    var e = this;
                    Object.keys(e.form).forEach((function(t) {
                        e.form[t].value = ""
                    }
                    ))
                },
                handleRedirect: function() {
                    var e = this
                      , t = e.$route.query
                      , o = t.redirectFullPath
                      , r = t.redirect;
                    if (o)
                        return window.location.href = o;
                    if (/\/toh5/.test(r)) {
                        var i = r.replace("/toh5", "/h5");
                        window.location.href = i
                    } else
                        e.reload(),
                        e.$router.replace(e.$route.query.redirect || "/")
                },
                handleSkipItemClick: function(e) {
                    this.$router.push({
                        path: e.link,
                        query: this.$route.query
                    })
                },
                filterThirdLogin: function() {
                    var e = arguments.length > 0 && void 0 !== arguments[0] ? arguments[0] : this.thirdLogin;
                    return Object.values(e).filter((function(e) {
                        return e.show
                    }
                    ))
                },
                handleThirdLoginClick: function(e) {
                    var t = this;
                    if (!t.protocol.isAgree)
                        return t.toast({
                            message: "请先勾选同意中国电信天翼云用户协议和隐私政策",
                            duration: 2e3
                        }),
                        !1;
                    var o = t.$route.query.redirect || ""
                      , r = o.includes("?") || o.includes("%3F");
                    o = r ? "/my" : o;
                    var i = encodeURIComponent(o || "/my");
                    window.open("/thirdLogin/".concat("wap", "/login/").concat(e.key, "?type=0&redirect=").concat(i), "_self")
                },
                handleQuery: function() {
                    var e = "";
                    try {
                        var t = this.$route.query.redirect
                          , o = A.a.parse(t, {
                            ignoreQueryPrefix: !0
                        });
                        o.email && (e = window.atob(o.email))
                    } catch (r) {
                        console.warn("incorrect email")
                    } finally {
                        this.form.account.value = e
                    }
                },
                handleAgent: function() {
                    var e = this.$route.query || {}
                      , t = e.redirect
                      , o = void 0 === t ? "" : t;
                    o.indexOf("accountManagerCommissionerId1") > -1 && 0 === Object.keys(this.userInfo).length && a()({
                        message: "申请入驻成为代理商前，请准备好已通过实名认证天翼云账号，谢谢！",
                        confirmButtonText: "我知道了",
                        title: ""
                    })
                },
                openProtocol: function(e) {
                    var t = this;
                    t.protocol.active = e,
                    t.protocol.show = !0
                },
                closeProtocol: function() {
                    var e = this;
                    e.protocol.show = !1
                },
                openPicVerifyDialog: function() {
                    var e = this;
                    b["O"].email(e.form.account.value) ? e.$refs["picVerifyDialog"].open({
                        account: Object(b["g"])(e.form.account.value),
                        getImgApi: w["w"],
                        verifyImgApi: w["z"],
                        isSendCode: !1
                    }) : e.toast(e.form.account.errorMsg)
                },
                handleSendCodeError: function(e) {
                    var t = this;
                    t.errorCallback(e)
                },
                handleVerifySuccess: function(e) {
                    var t = this;
                    t.$refs["picVerifyDialog"].close(),
                    this.picVerifyParam = e,
                    this.doLogin()
                }
            }
        }
          , C = j
          , N = (o("8df6"),
        o("2877"))
          , O = Object(N["a"])(C, r, i, !1, null, "7d8b4eb6", null);
        t["default"] = O.exports
    },
f79a: function(e, t, o) {}});