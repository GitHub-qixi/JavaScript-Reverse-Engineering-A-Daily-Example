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
}({_23:function(t, e, n) {
        "use strict";
        n.d(e, "b", (function() {
            return re
        }
        )),
        n.d(e, "a", (function() {
            return A
        }
        ));
        n(31),
        n(24),
        n(30),
        n(43),
        n(44);
        var r = n(6)
          , o = n(18)
          , c = (n(45),
        n(19),
        n(40),
        n(11),
        n(29),
        n(1))
          , l = n(54)
          , f = n(134)
          , h = n(85)
          , d = n.n(h)
          , m = n(42)
          , v = n.n(m)
          , y = n(86)
          , _ = n(22)
          , w = n(0);
        "scrollRestoration"in window.history && (Object(w.u)("manual"),
        window.addEventListener("beforeunload", (function() {
            Object(w.u)("auto")
        }
        )),
        window.addEventListener("load", (function() {
            Object(w.u)("manual")
        }
        )));
        function j(object, t) {
            var e = Object.keys(object);
            if (Object.getOwnPropertySymbols) {
                var n = Object.getOwnPropertySymbols(object);
                t && (n = n.filter((function(t) {
                    return Object.getOwnPropertyDescriptor(object, t).enumerable
                }
                ))),
                e.push.apply(e, n)
            }
            return e
        }
        function x(t) {
            for (var i = 1; i < arguments.length; i++) {
                var source = null != arguments[i] ? arguments[i] : {};
                i % 2 ? j(Object(source), !0).forEach((function(e) {
                    Object(o.a)(t, e, source[e])
                }
                )) : Object.getOwnPropertyDescriptors ? Object.defineProperties(t, Object.getOwnPropertyDescriptors(source)) : j(Object(source)).forEach((function(e) {
                    Object.defineProperty(t, e, Object.getOwnPropertyDescriptor(source, e))
                }
                ))
            }
            return t
        }
        var O = function() {};
        c.a.use(y.a);
        var C = {
            mode: "history",
            base: "/",
            linkActiveClass: "nuxt-link-active",
            linkExactActiveClass: "nuxt-link-exact-active",
            scrollBehavior: function(t, e, n) {
                var r = !1
                  , o = t !== e;
                n ? r = n : o && function(t) {
                    var e = Object(w.g)(t);
                    if (1 === e.length) {
                        var n = e[0].options;
                        return !1 !== (void 0 === n ? {} : n).scrollToTop
                    }
                    return e.some((function(t) {
                        var e = t.options;
                        return e && e.scrollToTop
                    }
                    ))
                }(t) && (r = {
                    x: 0,
                    y: 0
                });
                var c = window.$nuxt;
                return (!o || t.path === e.path && t.hash !== e.hash) && c.$nextTick((function() {
                    return c.$emit("triggerScroll")
                }
                )),
                new Promise((function(e) {
                    c.$once("triggerScroll", (function() {
                        if (t.hash) {
                            var n = t.hash;
                            void 0 !== window.CSS && void 0 !== window.CSS.escape && (n = "#" + window.CSS.escape(n.substr(1)));
                            try {
                                document.querySelector(n) && (r = {
                                    selector: n
                                })
                            } catch (t) {
                                console.warn("Failed to save scroll position. Please add CSS.escape() polyfill (https://github.com/mathiasbynens/CSS.escape).")
                            }
                        }
                        e(r)
                    }
                    ))
                }
                ))
            },
            routes: [{
                path: "/:PI",
                component: function() {
                    return Object(w.m)(n.e(4).then(n.bind(null, 365)))
                },
                name: "PI"
            }, {
                path: "/:PI?/pk",
                component: function() {
                    return Object(w.m)(n.e(21).then(n.bind(null, 366)))
                },
                name: "PI-pk"
            }, {
                path: "/:PI?/probability",
                component: function() {
                    return Object(w.m)(n.e(22).then(n.bind(null, 367)))
                },
                name: "PI-probability"
            }, {
                path: "/:PI?/report",
                component: function() {
                    return Object(w.m)(n.e(25).then(n.bind(null, 368)))
                },
                name: "PI-report"
            }, {
                path: "/:PI?/search",
                component: function() {
                    return Object(w.m)(n.e(29).then(n.bind(null, 369)))
                },
                name: "PI-search"
            }, {
                path: "/:PI?/vip",
                component: function() {
                    return Object(w.m)(n.e(31).then(n.bind(null, 370)))
                },
                name: "PI-vip"
            }, {
                path: "/:PI?/where",
                component: function() {
                    return Object(w.m)(n.e(33).then(n.bind(null, 371)))
                },
                name: "PI-where"
            }, {
                path: "/:PI?/info/agreement",
                component: function() {
                    return Object(w.m)(n.e(5).then(n.bind(null, 372)))
                },
                name: "PI-info-agreement"
            }, {
                path: "/:PI?/info/help",
                component: function() {
                    return Object(w.m)(n.e(6).then(n.bind(null, 373)))
                },
                name: "PI-info-help"
            }, {
                path: "/:PI?/info/privacy",
                component: function() {
                    return Object(w.m)(n.e(7).then(n.bind(null, 374)))
                },
                name: "PI-info-privacy"
            }, {
                path: "/:PI?/info/privilege",
                component: function() {
                    return Object(w.m)(n.e(8).then(n.bind(null, 375)))
                },
                name: "PI-info-privilege"
            }, {
                path: "/:PI?/info/team",
                component: function() {
                    return Object(w.m)(n.e(9).then(n.bind(null, 376)))
                },
                name: "PI-info-team"
            }, {
                path: "/:PI?/jicp/jicp_disc",
                component: function() {
                    return Object(w.m)(n.e(10).then(n.bind(null, 377)))
                },
                name: "PI-jicp-jicp_disc"
            }, {
                path: "/:PI?/jicp/jicp_hollod",
                component: function() {
                    return Object(w.m)(n.e(11).then(n.bind(null, 378)))
                },
                name: "PI-jicp-jicp_hollod"
            }, {
                path: "/:PI?/jicp/jicp_mbti",
                component: function() {
                    return Object(w.m)(n.e(12).then(n.bind(null, 379)))
                },
                name: "PI-jicp-jicp_mbti"
            }, {
                path: "/:PI?/jicp/jicp_mi",
                component: function() {
                    return Object(w.m)(n.e(13).then(n.bind(null, 380)))
                },
                name: "PI-jicp-jicp_mi"
            }, {
                path: "/:PI?/jicp/jicp_pstr",
                component: function() {
                    return Object(w.m)(n.e(14).then(n.bind(null, 381)))
                },
                name: "PI-jicp-jicp_pstr"
            }, {
                path: "/:PI?/jicp/jicp_sas",
                component: function() {
                    return Object(w.m)(n.e(15).then(n.bind(null, 382)))
                },
                name: "PI-jicp-jicp_sas"
            }, {
                path: "/:PI?/jicp/jicp_sds",
                component: function() {
                    return Object(w.m)(n.e(16).then(n.bind(null, 383)))
                },
                name: "PI-jicp-jicp_sds"
            }, {
                path: "/:PI?/major/details",
                component: function() {
                    return Object(w.m)(n.e(17).then(n.bind(null, 363)))
                },
                name: "PI-major-details"
            }, {
                path: "/:PI?/major/list",
                component: function() {
                    return Object(w.m)(n.e(18).then(n.bind(null, 384)))
                },
                name: "PI-major-list"
            }, {
                path: "/:PI?/news/details",
                component: function() {
                    return Object(w.m)(n.e(19).then(n.bind(null, 385)))
                },
                name: "PI-news-details"
            }, {
                path: "/:PI?/news/list",
                component: function() {
                    return Object(w.m)(n.e(20).then(n.bind(null, 386)))
                },
                name: "PI-news-list"
            }, {
                path: "/:PI?/probability/result",
                component: function() {
                    return Object(w.m)(n.e(23).then(n.bind(null, 387)))
                },
                name: "PI-probability-result"
            }, {
                path: "/:PI?/school/cwb",
                component: function() {
                    return Object(w.m)(n.e(26).then(n.bind(null, 388)))
                },
                name: "PI-school-cwb"
            }, {
                path: "/:PI?/school/details",
                component: function() {
                    return Object(w.m)(n.e(27).then(n.bind(null, 389)))
                },
                name: "PI-school-details"
            }, {
                path: "/:PI?/school/library",
                component: function() {
                    return Object(w.m)(n.e(28).then(n.bind(null, 364)))
                },
                name: "PI-school-library"
            }, {
                path: "/:PI?/vip/buy",
                component: function() {
                    return Object(w.m)(Promise.all([n.e(35), n.e(30)]).then(n.bind(null, 390)))
                },
                name: "PI-vip-buy"
            }, {
                path: "/:PI?/vip/success",
                component: function() {
                    return Object(w.m)(n.e(32).then(n.bind(null, 391)))
                },
                name: "PI-vip-success"
            }, {
                path: "/:PI?/rank/:type?",
                component: function() {
                    return Object(w.m)(n.e(24).then(n.bind(null, 392)))
                },
                name: "PI-rank-type"
            }],
            fallback: !1
        };
        function k(t, e) {
            var base = e._app && e._app.basePath || C.base
              , n = new y.a(x(x({}, C), {}, {
                base: base
            }))
              , r = n.push;
            n.push = function(t) {
                var e = arguments.length > 1 && void 0 !== arguments[1] ? arguments[1] : O
                  , n = arguments.length > 2 ? arguments[2] : void 0;
                return r.call(this, t, e, n)
            }
            ;
            var o = n.resolve.bind(n);
            return n.resolve = function(t, e, n) {
                return "string" == typeof t && (t = Object(_.c)(t)),
                o(t, e, n)
            }
            ,
            n
        }
        var P = {
            name: "NuxtChild",
            functional: !0,
            props: {
                nuxtChildKey: {
                    type: String,
                    default: ""
                },
                keepAlive: Boolean,
                keepAliveProps: {
                    type: Object,
                    default: void 0
                }
            },
            render: function(t, e) {
                var n = e.parent
                  , data = e.data
                  , r = e.props
                  , o = n.$createElement;
                data.nuxtChild = !0;
                for (var c = n, l = n.$nuxt.nuxt.transitions, f = n.$nuxt.nuxt.defaultTransition, h = 0; n; )
                    n.$vnode && n.$vnode.data.nuxtChild && h++,
                    n = n.$parent;
                data.nuxtChildDepth = h;
                var d = l[h] || f
                  , m = {};
                $.forEach((function(t) {
                    void 0 !== d[t] && (m[t] = d[t])
                }
                ));
                var v = {};
                I.forEach((function(t) {
                    "function" == typeof d[t] && (v[t] = d[t].bind(c))
                }
                ));
                var y = v.beforeEnter;
                if (v.beforeEnter = function(t) {
                    if (window.$nuxt.$nextTick((function() {
                        window.$nuxt.$emit("triggerScroll")
                    }
                    )),
                    y)
                        return y.call(c, t)
                }
                ,
                !1 === d.css) {
                    var _ = v.leave;
                    (!_ || _.length < 2) && (v.leave = function(t, e) {
                        _ && _.call(c, t),
                        c.$nextTick(e)
                    }
                    )
                }
                var w = o("routerView", data);
                return r.keepAlive && (w = o("keep-alive", {
                    props: r.keepAliveProps
                }, [w])),
                o("transition", {
                    props: m,
                    on: v
                }, [w])
            }
        }
          , $ = ["name", "mode", "appear", "css", "type", "duration", "enterClass", "leaveClass", "appearClass", "enterActiveClass", "enterActiveClass", "leaveActiveClass", "appearActiveClass", "enterToClass", "leaveToClass", "appearToClass"]
          , I = ["beforeEnter", "enter", "afterEnter", "enterCancelled", "beforeLeave", "leave", "afterLeave", "leaveCancelled", "beforeAppear", "appear", "afterAppear", "appearCancelled"]
          , S = {
            name: "error",
            layout: "empty",
            props: {
                error: {
                    type: Object,
                    default: null
                }
            },
            computed: {
                code: function(t) {
                    var e, n, r = t.error;
                    return null !== (e = null !== (n = null == r ? void 0 : r.code) && void 0 !== n ? n : null == r ? void 0 : r.statusCode) && void 0 !== e ? e : 500
                },
                message: function(t) {
                    var e, n = t.error;
                    return null !== (e = null == n ? void 0 : n.message) && void 0 !== e ? e : "应用发生错误异常"
                }
            },
            mounted: function() {
                var t = this;
                this.timer = setTimeout((function() {
                    t.jumpIndex()
                }
                ), 3e3)
            },
            beforeDestroy: function() {
                clearTimeout(this.timer)
            },
            methods: {
                jumpIndex: function() {
                    this.$router.replace("/" + (this.$store.state.PI || "00"))
                }
            }
        }
          , E = (n(177),
        n(4))
          , A = Object(E.a)(S, (function() {
            var t = this
              , e = t.$createElement
              , n = t._self._c || e;
            return n("div", {
                staticClass: "error bg-white footer-spacing"
            }, [n("div", {
                staticClass: "contains"
            }, [n("img", {
                staticClass: "error__img",
                attrs: {
                    src: "https://cdn.jizhy.com/res/error-img.png"
                }
            }), t._v(" "), n("h1", {
                staticClass: "error__code"
            }, [t._v(t._s(t.code))]), t._v(" "), n("div", {
                staticClass: "error__info"
            }, [404 === t.code ? [t._v("页面不存在，请检查url是否正确")] : 4004 === t.code ? [t._v("参数非法")] : 5e3 === t.code ? [t._v("哎呀，服务器开小差了，马上报告给客服（18664706718）")] : 3002 === t.code ? [t._v("操作过于频繁，请稍后再试")] : [t._v(t._s(t.message))]], 2)]), t._v(" "), n("button", {
                staticClass: "btn btn-success btn-lg btn-radius-sm margin-t",
                on: {
                    click: t.jumpIndex
                }
            }, [t._v("返回主页")])])
        }
        ), [], !1, null, null, null).exports
          , T = n(14)
          , R = (n(65),
        n(66),
        {
            name: "Nuxt",
            components: {
                NuxtChild: P,
                NuxtError: A
            },
            props: {
                nuxtChildKey: {
                    type: String,
                    default: void 0
                },
                keepAlive: Boolean,
                keepAliveProps: {
                    type: Object,
                    default: void 0
                },
                name: {
                    type: String,
                    default: "default"
                }
            },
            errorCaptured: function(t) {
                this.displayingNuxtError && (this.errorFromNuxtError = t,
                this.$forceUpdate())
            },
            computed: {
                routerViewKey: function() {
                    if (void 0 !== this.nuxtChildKey || this.$route.matched.length > 1)
                        return this.nuxtChildKey || Object(w.c)(this.$route.matched[0].path)(this.$route.params);
                    var t = Object(T.a)(this.$route.matched, 1)[0];
                    if (!t)
                        return this.$route.path;
                    var e = t.components.default;
                    if (e && e.options) {
                        var n = e.options;
                        if (n.key)
                            return "function" == typeof n.key ? n.key(this.$route) : n.key
                    }
                    return /\/$/.test(t.path) ? this.$route.path : this.$route.path.replace(/\/$/, "")
                }
            },
            beforeCreate: function() {
                c.a.util.defineReactive(this, "nuxt", this.$root.$options.nuxt)
            },
            render: function(t) {
                var e = this;
                return this.nuxt.err ? this.errorFromNuxtError ? (this.$nextTick((function() {
                    return e.errorFromNuxtError = !1
                }
                )),
                t("div", {}, [t("h2", "An error occurred while showing the error page"), t("p", "Unfortunately an error occurred and while showing the error page another error occurred"), t("p", "Error details: ".concat(this.errorFromNuxtError.toString())), t("nuxt-link", {
                    props: {
                        to: "/"
                    }
                }, "Go back to home")])) : (this.displayingNuxtError = !0,
                this.$nextTick((function() {
                    return e.displayingNuxtError = !1
                }
                )),
                t(A, {
                    props: {
                        error: this.nuxt.err
                    }
                })) : t("NuxtChild", {
                    key: this.routerViewKey,
                    props: this.$props
                })
            }
        })
          , L = (n(38),
        n(39),
        n(36),
        n(37),
        {
            name: "NuxtLoading",
            data: function() {
                return {
                    percent: 0,
                    show: !1,
                    canSucceed: !0,
                    reversed: !1,
                    skipTimerCount: 0,
                    rtl: !1,
                    throttle: 200,
                    duration: 5e3,
                    continuous: !1
                }
            },
            computed: {
                left: function() {
                    return !(!this.continuous && !this.rtl) && (this.rtl ? this.reversed ? "0px" : "auto" : this.reversed ? "auto" : "0px")
                }
            },
            beforeDestroy: function() {
                this.clear()
            },
            methods: {
                clear: function() {
                    clearInterval(this._timer),
                    clearTimeout(this._throttle),
                    this._timer = null
                },
                start: function() {
                    var t = this;
                    return this.clear(),
                    this.percent = 0,
                    this.reversed = !1,
                    this.skipTimerCount = 0,
                    this.canSucceed = !0,
                    this.throttle ? this._throttle = setTimeout((function() {
                        return t.startTimer()
                    }
                    ), this.throttle) : this.startTimer(),
                    this
                },
                set: function(t) {
                    return this.show = !0,
                    this.canSucceed = !0,
                    this.percent = Math.min(100, Math.max(0, Math.floor(t))),
                    this
                },
                get: function() {
                    return this.percent
                },
                increase: function(t) {
                    return this.percent = Math.min(100, Math.floor(this.percent + t)),
                    this
                },
                decrease: function(t) {
                    return this.percent = Math.max(0, Math.floor(this.percent - t)),
                    this
                },
                pause: function() {
                    return clearInterval(this._timer),
                    this
                },
                resume: function() {
                    return this.startTimer(),
                    this
                },
                finish: function() {
                    return this.percent = this.reversed ? 0 : 100,
                    this.hide(),
                    this
                },
                hide: function() {
                    var t = this;
                    return this.clear(),
                    setTimeout((function() {
                        t.show = !1,
                        t.$nextTick((function() {
                            t.percent = 0,
                            t.reversed = !1
                        }
                        ))
                    }
                    ), 500),
                    this
                },
                fail: function(t) {
                    return this.canSucceed = !1,
                    this
                },
                startTimer: function() {
                    var t = this;
                    this.show || (this.show = !0),
                    void 0 === this._cut && (this._cut = 1e4 / Math.floor(this.duration)),
                    this._timer = setInterval((function() {
                        t.skipTimerCount > 0 ? t.skipTimerCount-- : (t.reversed ? t.decrease(t._cut) : t.increase(t._cut),
                        t.continuous && (t.percent >= 100 || t.percent <= 0) && (t.skipTimerCount = 1,
                        t.reversed = !t.reversed))
                    }
                    ), 100)
                }
            },
            render: function(t) {
                var e = t(!1);
                return this.show && (e = t("div", {
                    staticClass: "nuxt-progress",
                    class: {
                        "nuxt-progress-notransition": this.skipTimerCount > 0,
                        "nuxt-progress-failed": !this.canSucceed
                    },
                    style: {
                        width: this.percent + "%",
                        left: this.left
                    }
                })),
                e
            }
        })
          , D = (n(178),
        Object(E.a)(L, undefined, undefined, !1, null, null, null).exports)
          , N = (n(179),
        {
            name: "nav-list",
            props: {
                title: String,
                list: Array
            },
            data: function() {
                return {
                    show: !1
                }
            },
            fetch: function() {}
        })
          , M = (n(180),
        Object(E.a)(N, (function() {
            var t = this
              , e = t.$createElement
              , n = t._self._c || e;
            return n("div", {
                class: {
                    "nav-list--active": t.show
                },
                on: {
                    mouseover: function(e) {
                        t.show = !0
                    },
                    mouseout: function(e) {
                        t.show = !1
                    }
                }
            }, [n("div", {
                staticClass: "flex flex-tbc"
            }, [n("span", [t._v(t._s(t.title))]), t._v(" "), n("i", {
                staticClass: "nav-list__arrow icon icon__arrow icon__arrow--b"
            })]), t._v(" "), n("ul", {
                staticClass: "nav-list__child radius-sm"
            }, t._l(t.list, (function(e, i) {
                return n("li", {
                    key: i,
                    staticClass: "nav-list__item"
                }, [n("nuxt-link", {
                    staticClass: "hover-up-move",
                    attrs: {
                        to: t.$url(e.path)
                    },
                    nativeOn: {
                        click: function(e) {
                            t.show = !1
                        }
                    }
                }, [t._v(t._s(e.name))])], 1)
            }
            )), 0)])
        }
        ), [], !1, null, null, null).exports)
          , address = {
            A: [{
                name: "安徽",
                PI: "34"
            }],
            B: [{
                name: "北京",
                PI: "11"
            }],
            C: [{
                name: "重庆",
                PI: "50"
            }],
            F: [{
                name: "福建",
                PI: "35"
            }],
            G: [{
                name: "甘肃",
                PI: "62"
            }, {
                name: "广东",
                PI: "44"
            }, {
                name: "广西",
                PI: "45"
            }, {
                name: "贵州",
                PI: "52"
            }],
            H: [{
                name: "海南",
                PI: "46"
            }, {
                name: "河北",
                PI: "13"
            }, {
                name: "黑龙江",
                PI: "23"
            }, {
                name: "河南",
                PI: "41"
            }, {
                name: "湖北",
                PI: "42"
            }, {
                name: "湖南",
                PI: "43"
            }],
            J: [{
                name: "江苏",
                PI: "32"
            }, {
                name: "江西",
                PI: "36"
            }, {
                name: "吉林",
                PI: "22"
            }],
            L: [{
                name: "辽宁",
                PI: "21"
            }],
            N: [{
                name: "内蒙古",
                PI: "15"
            }, {
                name: "宁夏",
                PI: "64"
            }],
            Q: [{
                name: "青海",
                PI: "63"
            }],
            S: [{
                name: "山东",
                PI: "37"
            }, {
                name: "上海",
                PI: "31"
            }, {
                name: "山西",
                PI: "14"
            }, {
                name: "陕西",
                PI: "61"
            }, {
                name: "四川",
                PI: "51"
            }],
            T: [{
                name: "天津",
                PI: "12"
            }],
            X: [{
                name: "新疆",
                PI: "65"
            }, {
                name: "西藏",
                PI: "54",
                disabel: !0
            }],
            Y: [{
                name: "云南",
                PI: "53"
            }],
            Z: [{
                name: "浙江",
                PI: "33"
            }]
        }
          , dialog = n(92)
          , F = "98357f659cf8fb6001cff80f7c6b85f2"
          , U = "146fd1e66513611ac7af69f21f1d7725"
          , B = ["PI-school-cwb", "PI-where", "PI-probability", "PI-report"]
          , z = n(184)
          , V = {
            name: "jAddress",
            components: {
                jDialog: dialog.default
            },
            data: function() {
                return {
                    prov: address
                }
            },
            mounted: function() {
                var t = this.$store.state.PI;
                t && z.set("PI", t, {
                    expires: 90
                })
            },
            methods: {
                jump: function(data) {
                    var t = data.PI;
                    if (data.disabel)
                        this.$store.commit("showMessage", "暂不支持该地区");
                    else {
                        if (z.set("PI", t, {
                            expires: 90
                        }),
                        data.PI !== this.$store.state.PI) {
                            this.$store.commit("setPI", t);
                            var e = this.$route;
                            B.indexOf(e.name) > -1 ? this.$router.replace("/".concat(t).concat(e.path.substr(3))) : this.$router.replace("/" + t)
                        }
                        this.$emit("hide")
                    }
                }
            }
        }
          , H = (n(185),
        Object(E.a)(V, (function() {
            var t = this
              , e = t.$createElement
              , n = t._self._c || e;
            return n("j-dialog", {
                attrs: {
                    "can-close": !1
                }
            }, [n("div", {
                directives: [{
                    name: "show",
                    rawName: "v-show",
                    value: t.prov,
                    expression: "prov"
                }],
                staticClass: "j-address"
            }, [n("div", {
                staticClass: "j-address__form"
            }, [n("div", {
                staticClass: "j-address__head color-success"
            }, [n("h2", {
                staticClass: "j-address__title"
            }, [t._v("请选择你的省份：")])]), t._v(" "), n("div", {
                staticClass: "j-address__c"
            }, [n("div", {
                staticClass: "j-address__list"
            }, t._l(t.prov, (function(e, r) {
                return n("div", {
                    key: r,
                    staticClass: "j-address__item"
                }, [n("span", {
                    staticClass: "j-address__letter"
                }, [t._v(t._s(r))]), t._v(" "), t._l(e, (function(e) {
                    return n("a", {
                        key: e.PI,
                        staticClass: "j-address__prov",
                        class: {
                            "j-address__prov--on": e.PI === t.$store.state.PI
                        },
                        attrs: {
                            href: "/" + e.PI
                        },
                        on: {
                            click: function(n) {
                                return n.preventDefault(),
                                t.jump(e)
                            }
                        }
                    }, [t._v(t._s(e.name))])
                }
                ))], 2)
            }
            )), 0)])])])])
        }
        ), [], !1, null, null, null).exports)
          , J = {
            name: "backTop",
            data: function() {
                return {
                    start: +new Date,
                    show: !1
                }
            },
            mounted: function() {
                document.addEventListener("scroll", this.scrollToTop),
                this.el = document.documentElement
            },
            methods: {
                scrollToTop: function(t) {
                    var e = this
                      , n = +new Date;
                    clearTimeout(this.timer),
                    n > this.start ? (this.handleShow(t),
                    this.start = n + 500) : this.timer = setTimeout((function() {
                        e.handleShow(t)
                    }
                    ), 500)
                },
                handleShow: function(t) {
                    var e = this.el.scrollTop;
                    this.show = e > 200
                },
                goTop: function() {
                    document.body.scrollIntoView({
                        behavior: "smooth",
                        block: "start"
                    })
                },
                destroyed: function() {
                    document.removeEventListener("scroll", this.scrollToTop)
                }
            }
        }
          , K = (n(186),
        Object(E.a)(J, (function() {
            var t = this
              , e = t.$createElement
              , n = t._self._c || e;
            return n("transition", {
                attrs: {
                    name: "slide-fade"
                }
            }, [n("span", {
                directives: [{
                    name: "show",
                    rawName: "v-show",
                    value: t.show,
                    expression: "show"
                }],
                staticClass: "go-top",
                on: {
                    click: t.goTop
                }
            }, [n("img", {
                staticClass: "go-top__icon",
                attrs: {
                    src: "https://cdn.jizhy.com/res/svg/icon-arrow-r.svg",
                    alt: "返回顶部"
                }
            })])])
        }
        ), [], !1, null, null, null).exports)
          , Q = {
            name: "message",
            data: function() {
                return {
                    isShow: !1
                }
            },
            computed: {
                message: function() {
                    return this.$store.state.message
                }
            },
            watch: {
                message: function(t) {
                    var e = this;
                    t && (this.timer && clearTimeout(this.timer),
                    this.timer = setTimeout((function() {
                        e.$store.commit("hideMessage"),
                        e.timer = null
                    }
                    ), 1500)),
                    this.isShow = !!t
                }
            }
        }
          , X = (n(187),
        Object(E.a)(Q, (function() {
            var t = this
              , e = t.$createElement
              , n = t._self._c || e;
            return n("div", {
                staticClass: "j-message",
                class: {
                    "j-message--show": t.isShow
                }
            }, [n("div", {
                staticClass: "j-message__c"
            }, [t._v(t._s(t.message))])])
        }
        ), [], !1, null, null, null).exports)
          , W = n(20)
          , G = n(123);
        function Y(t) {
            var e = t.target;
            "IMG" !== e.tagName || e.dataset.error || (e.src = "https://cdn.jizhy.com/res/svg/school-bitmap--grey.svg")
        }
        var Z = {
            name: "layouts",
            middleware: "default",
            components: {
                navList: M,
                jAddress: H,
                backtop: K,
                message: X
            },
            data: function() {
                return {
                    provShow: !1,
                    provMap: W.a,
                    rankClass: G.a,
                    volunteerClass: [{
                        path: "/school/cwb",
                        name: "智能填报"
                    }, {
                        path: "/probability",
                        name: "测录取概率"
                    }, {
                        path: "/where",
                        name: "同分去向"
                    }, {
                        path: "/report",
                        name: "成绩分析"
                    }],
                    J_data: [{
                        path: "/jicp/jicp_mbti",
                        name: "MBTI职业性格评估"
                    }, {
                        path: "/jicp/jicp_hollod",
                        name: "霍兰德职业兴趣评估"
                    }, {
                        path: "/jicp/jicp_disc",
                        name: "DISC职业个性评估"
                    }, {
                        path: "/jicp/jicp_mi",
                        name: "多元智能理论评估"
                    }, {
                        path: "/jicp/jicp_pstr",
                        name: "心理压力评估"
                    }, {
                        path: "/jicp/jicp_sas",
                        name: "SAS焦虑自我评估"
                    }, {
                        path: "/jicp/jicp_sds",
                        name: "SDS抑郁自我评估"
                    }],
                    searchVal: "",
                    appRight: !1,
                    timer: "",
                    copyrightYear: (new Date).getFullYear()
                }
            },
            created: function() {
                this.openAddress()
            },
            mounted: function() {
                var t = this;
                window.addEventListener("error", Y, !0);
                var e = this.$route.query.searchVal;
                e && (this.searchVal = e),
                window.addEventListener("resize", (function() {
                    clearTimeout(t.timer),
                    t.timer = setTimeout(t.setAppPosition, 500)
                }
                )),
                this.setAppPosition()
            },
            watch: {
                $route: function(t) {
                    this.openAddress()
                }
            },
            methods: {
                openAddress: function() {
                    var t = this.$route
                      , e = t.query
                      , n = t.params;
                    ("node" === e.fr && e.address || "00" === n.PI) && (this.provShow = !0)
                },
                search: function() {
                    var t = this.searchVal;
                    if (t) {
                        var e = this.$route;
                        if (e.query.searchVal !== t || "PI-search" !== e.name) {
                            var data = {
                                path: "/".concat(this.$route.params.PI, "/search"),
                                query: {
                                    searchVal: t
                                }
                            };
                            "PI-search" === this.$route.name ? this.$router.replace(data) : this.$router.push(data)
                        }
                    }
                },
                setAppPosition: function() {
                    var t = document.documentElement.clientWidth || document.body.clientWidth;
                    this.appRight = t < 1600
                }
            },
            destroy: function() {
                window.removeEventListener("error", Y, !0)
            }
        }
          , tt = (n(188),
        Object(E.a)(Z, (function() {
            var t = this
              , e = t.$createElement
              , n = t._self._c || e;
            return n("div", {
                staticClass: "layouts"
            }, [n("header", {
                staticClass: "j-header"
            }, [n("div", {
                staticClass: "contains flex flex-tbc flex-lrsb"
            }, [n("div", {
                staticClass: "flex flex-center"
            }, [n("nuxt-link", {
                staticClass: "j-header__logo-c",
                attrs: {
                    to: t.$url("")
                }
            }, [n("img", {
                staticClass: "j-header__logo",
                attrs: {
                    src: "https://cdn.jizhy.com/res/logo-slogan.png",
                    alt: "极志愿"
                }
            })]), t._v(" "), n("i", {
                staticClass: "j-header__spacing"
            }), t._v(" "), n("span", {
                staticClass: "flex flex-center j-header__address radius-sm",
                on: {
                    click: function(e) {
                        t.provShow = !0
                    }
                }
            }, [t._v("\n          " + t._s(t.provMap[t.$route.params.PI] || "全国") + "\n          "), n("i", {
                staticClass: "j-header__address-arrow"
            })])], 1), t._v(" "), n("div", {
                staticClass: "flex flex-tbc"
            }, [n("nuxt-link", {
                staticClass: "j-header__nav",
                attrs: {
                    to: t.$url("/school/library")
                }
            }, [t._v("挑大学")]), t._v(" "), n("nuxt-link", {
                staticClass: "j-header__nav",
                attrs: {
                    to: t.$url("/major/list?DI=7")
                }
            }, [t._v("选专业")]), t._v(" "), n("nav-list", {
                staticClass: "j-header__nav",
                attrs: {
                    title: "排行榜",
                    list: t.rankClass
                }
            }), t._v(" "), n("nav-list", {
                staticClass: "j-header__nav",
                attrs: {
                    title: "填志愿",
                    list: t.volunteerClass
                }
            }), t._v(" "), n("nav-list", {
                staticClass: "j-header__nav",
                attrs: {
                    title: "职业测试",
                    list: t.J_data
                }
            }), t._v(" "), n("nuxt-link", {
                staticClass: "j-header__nav j-header__vip-center flex flex-tbc",
                attrs: {
                    to: t.$url("/vip")
                }
            }, [n("img", {
                attrs: {
                    src: "https://cdn.jizhy.com/res/pc/svg/vip-center.svg",
                    alt: "会员专区"
                }
            })]), t._v(" "), n("label", {
                staticClass: "j-header__search-box flex flex-tbc flex-auto-height"
            }, [n("input", {
                directives: [{
                    name: "model",
                    rawName: "v-model",
                    value: t.searchVal,
                    expression: "searchVal"
                }],
                staticClass: "j-header__search flex-auto-width",
                attrs: {
                    type: "text",
                    placeholder: "搜索大学/专业",
                    maxlength: "12"
                },
                domProps: {
                    value: t.searchVal
                },
                on: {
                    keyup: function(e) {
                        return !e.type.indexOf("key") && t._k(e.keyCode, "enter", 13, e.key, "Enter") ? null : t.search()
                    },
                    input: function(e) {
                        e.target.composing || (t.searchVal = e.target.value)
                    }
                }
            }), t._v(" "), n("span", {
                staticClass: "j-header__search-icon",
                attrs: {
                    alt: "搜索大学/专业"
                },
                on: {
                    click: function(e) {
                        return t.search()
                    }
                }
            })])], 1)])]), t._v(" "), n("div", {
                staticClass: "j-content"
            }, [n("nuxt")], 1), t._v(" "), n("footer", {
                staticClass: "j-footer"
            }, [n("div", {
                staticClass: "contains pr"
            }, [n("div", {
                staticClass: "flex flex-lrc"
            }, [n("ul", {
                staticClass: "j-footer__item"
            }, [t._m(0), t._v(" "), n("li", {
                staticClass: "j-footer__link"
            }, [n("nuxt-link", {
                staticClass: "link",
                attrs: {
                    to: t.$url("/info/team")
                }
            }, [t._v("团队介绍")])], 1), t._v(" "), n("li", {
                staticClass: "j-footer__link"
            }, [n("nuxt-link", {
                staticClass: "link",
                attrs: {
                    to: t.$url("/info/agreement")
                }
            }, [t._v("用户协议")])], 1), t._v(" "), n("li", {
                staticClass: "j-footer__link"
            }, [n("nuxt-link", {
                staticClass: "link",
                attrs: {
                    to: t.$url("/info/privacy")
                }
            }, [t._v("隐私政策")])], 1)]), t._v(" "), n("ul", {
                staticClass: "j-footer__item"
            }, [t._m(1), t._v(" "), n("li", {
                staticClass: "j-footer__link"
            }, [n("nuxt-link", {
                staticClass: "link",
                attrs: {
                    to: t.$url("/info/privilege")
                }
            }, [t._v("VIP特权说明")])], 1), t._v(" "), n("li", {
                staticClass: "j-footer__link"
            }, [n("nuxt-link", {
                staticClass: "link",
                attrs: {
                    to: t.$url("/info/help")
                }
            }, [t._v("新手帮助")])], 1), t._v(" "), t._m(2)]), t._v(" "), t._m(3), t._v(" "), t._m(4)]), t._v(" "), n("div", {
                staticClass: "j-footer__copyright flex flex-center"
            }, [n("span", [t._v("©" + t._s(t.copyrightYear) + " 八斗智能科技（广州）有限公司 版权所有 | ")]), t._v(" "), n("a", {
                attrs: {
                    href: "https://beian.miit.gov.cn/"
                }
            }, [t._v("粤ICP备19009345号 | ")]), t._v(" "), t._m(5)])])]), t._v(" "), n("div", {
                staticClass: "j-app",
                class: {
                    "j-app--right": t.appRight
                }
            }, [n("img", {
                staticClass: "j-app__code",
                attrs: {
                    src: "https://cdn.jizhy.com/qrcode/code-app.png",
                    alt: "极志愿APP"
                }
            }), t._v(" "), n("p", {
                staticClass: "j-app__info1"
            }, [t._v("下载极志愿APP")]), t._v(" "), t._m(6)]), t._v(" "), n("j-address", {
                directives: [{
                    name: "show",
                    rawName: "v-show",
                    value: t.provShow,
                    expression: "provShow"
                }],
                on: {
                    hide: function(e) {
                        t.provShow = !1
                    }
                }
            }), t._v(" "), n("backtop"), t._v(" "), n("message")], 1)
        }
        ), [function() {
            var t = this
              , e = t.$createElement
              , n = t._self._c || e;
            return n("li", {
                staticClass: "j-footer__title"
            }, [n("h3", [t._v("关于我们")])])
        }
        , function() {
            var t = this
              , e = t.$createElement
              , n = t._self._c || e;
            return n("li", {
                staticClass: "j-footer__title"
            }, [n("h3", [t._v("常见问题")])])
        }
        , function() {
            var t = this
              , e = t.$createElement
              , n = t._self._c || e;
            return n("li", {
                staticClass: "j-footer__link"
            }, [n("a", {
                staticClass: "link",
                attrs: {
                    href: "https://www.jizhy.com/home",
                    target: "_blank"
                }
            }, [t._v("产品介绍")])])
        }
        , function() {
            var t = this
              , e = t.$createElement
              , n = t._self._c || e;
            return n("ul", {
                staticClass: "j-footer__item"
            }, [n("li", {
                staticClass: "j-footer__title"
            }, [n("h3", [t._v("商务合作")])]), t._v(" "), n("li", {
                staticClass: "j-footer__link"
            }, [t._v("邓老师")]), t._v(" "), n("li", {
                staticClass: "j-footer__link"
            }, [t._v("电话：18664706718")]), t._v(" "), n("li", {
                staticClass: "j-footer__link"
            }, [t._v("E-mail：bd@jizhy.com")])])
        }
        , function() {
            var t = this
              , e = t.$createElement
              , n = t._self._c || e;
            return n("ul", {
                staticClass: "j-footer__item"
            }, [n("li", {
                staticClass: "j-footer__title"
            }, [n("h3", [t._v("联系我们")])]), t._v(" "), n("li", {
                staticClass: "j-footer__link"
            }, [t._v("客服热线：18664706718")]), t._v(" "), n("li", {
                staticClass: "j-footer__link"
            }, [t._v("客服微信：Jizhiyuan1205")]), t._v(" "), n("li", {
                staticClass: "j-footer__link"
            }, [t._v("意见反馈：kefu@jizhy.com")])])
        }
        , function() {
            var t = this
              , e = t.$createElement
              , n = t._self._c || e;
            return n("a", {
                staticClass: "flex-inline flex-tbc",
                attrs: {
                    href: "http://www.beian.gov.cn/portal/registerSystemInfo?recordcode=44010602010322"
                }
            }, [n("img", {
                attrs: {
                    src: "https://cdn.jizhy.com/res/gongan.png"
                }
            }), t._v(" "), n("span", [t._v(" 粤公网安备 44010602010322号")])])
        }
        , function() {
            var t = this
              , e = t.$createElement
              , n = t._self._c || e;
            return n("p", {
                staticClass: "j-app__info2"
            }, [n("span", [t._v("免费")]), t._v("体验更多优质功能")])
        }
        ], !1, null, null, null).exports)
          , et = {
            name: "empty",
            middleware: "default"
        }
          , nt = Object(E.a)(et, (function() {
            var t = this.$createElement
              , e = this._self._c || t;
            return e("div", {
                staticClass: "empty"
            }, [e("nuxt")], 1)
        }
        ), [], !1, null, null, null).exports;
        function ot(t, e) {
            var n = "undefined" != typeof Symbol && t[Symbol.iterator] || t["@@iterator"];
            if (!n) {
                if (Array.isArray(t) || (n = function(t, e) {
                    if (!t)
                        return;
                    if ("string" == typeof t)
                        return at(t, e);
                    var n = Object.prototype.toString.call(t).slice(8, -1);
                    "Object" === n && t.constructor && (n = t.constructor.name);
                    if ("Map" === n || "Set" === n)
                        return Array.from(t);
                    if ("Arguments" === n || /^(?:Ui|I)nt(?:8|16|32)(?:Clamped)?Array$/.test(n))
                        return at(t, e)
                }(t)) || e && t && "number" == typeof t.length) {
                    n && (t = n);
                    var i = 0
                      , r = function() {};
                    return {
                        s: r,
                        n: function() {
                            return i >= t.length ? {
                                done: !0
                            } : {
                                done: !1,
                                value: t[i++]
                            }
                        },
                        e: function(t) {
                            throw t
                        },
                        f: r
                    }
                }
                throw new TypeError("Invalid attempt to iterate non-iterable instance.\nIn order to be iterable, non-array objects must have a [Symbol.iterator]() method.")
            }
            var o, c = !0, l = !1;
            return {
                s: function() {
                    n = n.call(t)
                },
                n: function() {
                    var t = n.next();
                    return c = t.done,
                    t
                },
                e: function(t) {
                    l = !0,
                    o = t
                },
                f: function() {
                    try {
                        c || null == n.return || n.return()
                    } finally {
                        if (l)
                            throw o
                    }
                }
            }
        }
        function at(t, e) {
            (null == e || e > t.length) && (e = t.length);
            for (var i = 0, n = new Array(e); i < e; i++)
                n[i] = t[i];
            return n
        }
        var it = {
            _default: Object(w.s)(tt),
            _empty: Object(w.s)(nt)
        }
          , st = {
            render: function(t, e) {
                var n = t("NuxtLoading", {
                    ref: "loading"
                })
                  , r = t(this.layout || "nuxt")
                  , o = t("div", {
                    domProps: {
                        id: "__layout"
                    },
                    key: this.layoutName
                }, [r])
                  , c = t("transition", {
                    props: {
                        name: "layout",
                        mode: "out-in"
                    },
                    on: {
                        beforeEnter: function(t) {
                            window.$nuxt.$nextTick((function() {
                                window.$nuxt.$emit("triggerScroll")
                            }
                            ))
                        }
                    }
                }, [o]);
                return t("div", {
                    domProps: {
                        id: "__nuxt"
                    }
                }, [n, c])
            },
            data: function() {
                return {
                    isOnline: !0,
                    layout: null,
                    layoutName: "",
                    nbFetching: 0
                }
            },
            beforeCreate: function() {
                c.a.util.defineReactive(this, "nuxt", this.$options.nuxt)
            },
            created: function() {
                this.$root.$options.$nuxt = this,
                window.$nuxt = this,
                this.refreshOnlineStatus(),
                window.addEventListener("online", this.refreshOnlineStatus),
                window.addEventListener("offline", this.refreshOnlineStatus),
                this.error = this.nuxt.error,
                this.context = this.$options.context
            },
            mounted: function() {
                var t = this;
                return Object(r.a)(regeneratorRuntime.mark((function e() {
                    return regeneratorRuntime.wrap((function(e) {
                        for (; ; )
                            switch (e.prev = e.next) {
                            case 0:
                                t.$loading = t.$refs.loading;
                            case 1:
                            case "end":
                                return e.stop()
                            }
                    }
                    ), e)
                }
                )))()
            },
            watch: {
                "nuxt.err": "errorChanged"
            },
            computed: {
                isOffline: function() {
                    return !this.isOnline
                },
                isFetching: function() {
                    return this.nbFetching > 0
                }
            },
            methods: {
                refreshOnlineStatus: function() {
                    void 0 === window.navigator.onLine ? this.isOnline = !0 : this.isOnline = window.navigator.onLine
                },
                refresh: function() {
                    var t = this;
                    return Object(r.a)(regeneratorRuntime.mark((function e() {
                        var n, r;
                        return regeneratorRuntime.wrap((function(e) {
                            for (; ; )
                                switch (e.prev = e.next) {
                                case 0:
                                    if ((n = Object(w.h)(t.$route)).length) {
                                        e.next = 3;
                                        break
                                    }
                                    return e.abrupt("return");
                                case 3:
                                    return t.$loading.start(),
                                    r = n.map((function(e) {
                                        var p = [];
                                        if (e.$options.fetch && e.$options.fetch.length && p.push(Object(w.q)(e.$options.fetch, t.context)),
                                        e.$fetch)
                                            p.push(e.$fetch());
                                        else {
                                            var n, r = ot(Object(w.e)(e.$vnode.componentInstance));
                                            try {
                                                for (r.s(); !(n = r.n()).done; ) {
                                                    var component = n.value;
                                                    p.push(component.$fetch())
                                                }
                                            } catch (t) {
                                                r.e(t)
                                            } finally {
                                                r.f()
                                            }
                                        }
                                        return e.$options.asyncData && p.push(Object(w.q)(e.$options.asyncData, t.context).then((function(t) {
                                            for (var n in t)
                                                c.a.set(e.$data, n, t[n])
                                        }
                                        ))),
                                        Promise.all(p)
                                    }
                                    )),
                                    e.prev = 5,
                                    e.next = 8,
                                    Promise.all(r);
                                case 8:
                                    e.next = 15;
                                    break;
                                case 10:
                                    e.prev = 10,
                                    e.t0 = e.catch(5),
                                    t.$loading.fail(e.t0),
                                    Object(w.k)(e.t0),
                                    t.error(e.t0);
                                case 15:
                                    t.$loading.finish();
                                case 16:
                                case "end":
                                    return e.stop()
                                }
                        }
                        ), e, null, [[5, 10]])
                    }
                    )))()
                },
                errorChanged: function() {
                    if (this.nuxt.err) {
                        this.$loading && (this.$loading.fail && this.$loading.fail(this.nuxt.err),
                        this.$loading.finish && this.$loading.finish());
                        var t = (A.options || A).layout;
                        "function" == typeof t && (t = t(this.context)),
                        this.setLayout(t)
                    }
                },
                setLayout: function(t) {
                    return t && it["_" + t] || (t = "default"),
                    this.layoutName = t,
                    this.layout = it["_" + t],
                    this.layout
                },
                loadLayout: function(t) {
                    return t && it["_" + t] || (t = "default"),
                    Promise.resolve(it["_" + t])
                }
            },
            components: {
                NuxtLoading: D
            }
        };
        c.a.use(l.a);
        var ct = {};
        (ct = function(t, e) {
            if ((t = t.default || t).commit)
                throw new Error("[nuxt] ".concat(e, " should export a method that returns a Vuex instance."));
            return "function" != typeof t && (t = Object.assign({}, t)),
            function(t, e) {
                if (t.state && "function" != typeof t.state) {
                    console.warn("'state' should be a method that returns an object in ".concat(e));
                    var n = Object.assign({}, t.state);
                    t = Object.assign({}, t, {
                        state: function() {
                            return n
                        }
                    })
                }
                return t
            }(t, e)
        }(n(189), "store/index.js")).modules = ct.modules || {};
        var ut = ct instanceof Function ? ct : function() {
            return new l.a.Store(Object.assign({
                strict: !1
            }, ct))
        }
        ;
        var lt = n(55)
          , ft = n.n(lt)
          , ht = n(13);
        function pt(t) {
            return null !== t && "object" === Object(ht.a)(t)
        }
        function mt(t, e) {
            var n = arguments.length > 2 && void 0 !== arguments[2] ? arguments[2] : "."
              , r = arguments.length > 3 ? arguments[3] : void 0;
            if (!pt(e))
                return mt(t, {}, n, r);
            var o = Object.assign({}, e);
            for (var c in t)
                if ("__proto__" !== c && "constructor" !== c) {
                    var l = t[c];
                    null != l && (r && r(o, c, l, n) || (Array.isArray(l) && Array.isArray(o[c]) ? o[c] = o[c].concat(l) : pt(l) && pt(o[c]) ? o[c] = mt(l, o[c], (n ? "".concat(n, ".") : "") + c.toString(), r) : o[c] = l))
                }
            return o
        }
        function vt(t) {
            return function() {
                for (var e = arguments.length, n = new Array(e), r = 0; r < e; r++)
                    n[r] = arguments[r];
                return n.reduce((function(p, e) {
                    return mt(p, e, "", t)
                }
                ), {})
            }
        }
        var yt = vt();
        yt.fn = vt((function(t, e, n, r) {
            if (void 0 !== t[e] && "function" == typeof n)
                return t[e] = n(t[e]),
                !0
        }
        )),
        yt.arrayFn = vt((function(t, e, n, r) {
            if (Array.isArray(t[e]) && "function" == typeof n)
                return t[e] = n(t[e]),
                !0
        }
        )),
        yt.extend = vt;
        var bt = yt;
        function gt(object, t) {
            var e = Object.keys(object);
            if (Object.getOwnPropertySymbols) {
                var n = Object.getOwnPropertySymbols(object);
                t && (n = n.filter((function(t) {
                    return Object.getOwnPropertyDescriptor(object, t).enumerable
                }
                ))),
                e.push.apply(e, n)
            }
            return e
        }
        function _t(t) {
            for (var i = 1; i < arguments.length; i++) {
                var source = null != arguments[i] ? arguments[i] : {};
                i % 2 ? gt(Object(source), !0).forEach((function(e) {
                    Object(o.a)(t, e, source[e])
                }
                )) : Object.getOwnPropertyDescriptors ? Object.defineProperties(t, Object.getOwnPropertyDescriptors(source)) : gt(Object(source)).forEach((function(e) {
                    Object.defineProperty(t, e, Object.getOwnPropertyDescriptor(source, e))
                }
                ))
            }
            return t
        }
        function wt(t, e) {
            var n = "undefined" != typeof Symbol && t[Symbol.iterator] || t["@@iterator"];
            if (!n) {
                if (Array.isArray(t) || (n = function(t, e) {
                    if (!t)
                        return;
                    if ("string" == typeof t)
                        return jt(t, e);
                    var n = Object.prototype.toString.call(t).slice(8, -1);
                    "Object" === n && t.constructor && (n = t.constructor.name);
                    if ("Map" === n || "Set" === n)
                        return Array.from(t);
                    if ("Arguments" === n || /^(?:Ui|I)nt(?:8|16|32)(?:Clamped)?Array$/.test(n))
                        return jt(t, e)
                }(t)) || e && t && "number" == typeof t.length) {
                    n && (t = n);
                    var i = 0
                      , r = function() {};
                    return {
                        s: r,
                        n: function() {
                            return i >= t.length ? {
                                done: !0
                            } : {
                                done: !1,
                                value: t[i++]
                            }
                        },
                        e: function(t) {
                            throw t
                        },
                        f: r
                    }
                }
                throw new TypeError("Invalid attempt to iterate non-iterable instance.\nIn order to be iterable, non-array objects must have a [Symbol.iterator]() method.")
            }
            var o, c = !0, l = !1;
            return {
                s: function() {
                    n = n.call(t)
                },
                n: function() {
                    var t = n.next();
                    return c = t.done,
                    t
                },
                e: function(t) {
                    l = !0,
                    o = t
                },
                f: function() {
                    try {
                        c || null == n.return || n.return()
                    } finally {
                        if (l)
                            throw o
                    }
                }
            }
        }
        function jt(t, e) {
            (null == e || e > t.length) && (e = t.length);
            for (var i = 0, n = new Array(e); i < e; i++)
                n[i] = t[i];
            return n
        }
        for (var xt = {
            setBaseURL: function(t) {
                this.defaults.baseURL = t
            },
            setHeader: function(t, e) {
                var n, r = arguments.length > 2 && void 0 !== arguments[2] ? arguments[2] : "common", o = wt(Array.isArray(r) ? r : [r]);
                try {
                    for (o.s(); !(n = o.n()).done; ) {
                        var c = n.value;
                        e ? this.defaults.headers[c][t] = e : delete this.defaults.headers[c][t]
                    }
                } catch (t) {
                    o.e(t)
                } finally {
                    o.f()
                }
            },
            setToken: function(t, e) {
                var n = arguments.length > 2 && void 0 !== arguments[2] ? arguments[2] : "common"
                  , r = t ? (e ? e + " " : "") + t : null;
                this.setHeader("Authorization", r, n)
            },
            onRequest: function(t) {
                this.interceptors.request.use((function(e) {
                    return t(e) || e
                }
                ))
            },
            onResponse: function(t) {
                this.interceptors.response.use((function(e) {
                    return t(e) || e
                }
                ))
            },
            onRequestError: function(t) {
                this.interceptors.request.use(void 0, (function(e) {
                    return t(e) || Promise.reject(e)
                }
                ))
            },
            onResponseError: function(t) {
                this.interceptors.response.use(void 0, (function(e) {
                    return t(e) || Promise.reject(e)
                }
                ))
            },
            onError: function(t) {
                this.onRequestError(t),
                this.onResponseError(t)
            },
            create: function(t) {
                return Pt(bt(t, this.defaults))
            }
        }, Ot = function() {
            var t = kt[Ct];
            xt["$" + t] = function() {
                return this[t].apply(this, arguments).then((function(t) {
                    return t && t.data
                }
                ))
            }
        }, Ct = 0, kt = ["request", "delete", "get", "head", "options", "post", "put", "patch"]; Ct < kt.length; Ct++)
            Ot();
        var Pt = function(t) {
            var e = ft.a.create(t);
            return e.CancelToken = ft.a.CancelToken,
            e.isCancel = ft.a.isCancel,
            function(t) {
                for (var e in xt)
                    t[e] = xt[e].bind(t)
            }(e),
            e.onRequest((function(t) {
                t.headers = _t(_t({}, e.defaults.headers.common), t.headers)
            }
            )),
            $t(e),
            e
        }
          , $t = function(t) {
            var e = {
                finish: function() {},
                start: function() {},
                fail: function() {},
                set: function() {}
            }
              , n = function() {
                var t = "undefined" != typeof window && window.$nuxt;
                return t && t.$loading && t.$loading.set ? t.$loading : e
            }
              , r = 0;
            t.onRequest((function(t) {
                t && !1 === t.progress || r++
            }
            )),
            t.onResponse((function(t) {
                t && t.config && !1 === t.config.progress || --r <= 0 && (r = 0,
                n().finish())
            }
            )),
            t.onError((function(t) {
                t && t.config && !1 === t.config.progress || (r--,
                ft.a.isCancel(t) ? r <= 0 && (r = 0,
                n().finish()) : (n().fail(),
                n().finish()))
            }
            ));
            var o = function(t) {
                if (r && t.total) {
                    var progress = 100 * t.loaded / (t.total * r);
                    n().set(Math.min(100, progress))
                }
            };
            t.defaults.onUploadProgress = o,
            t.defaults.onDownloadProgress = o
        }
          , It = function(t, e) {
            var n = t.$config && t.$config.axios || {}
              , r = n.browserBaseURL || n.browserBaseUrl || n.baseURL || n.baseUrl || "https://www.jizhy.com";
            var o = Pt({
                baseURL: r,
                headers: {
                    common: {
                        Accept: "application/json, text/plain, */*"
                    },
                    delete: {},
                    get: {},
                    head: {},
                    post: {},
                    put: {},
                    patch: {}
                }
            });
            t.$axios = o,
            e("axios", o)
        }
          , main = function(t, e) {
            var n = t.store;
            e("url", (function(t) {
                var e = n.state.PI || "00";
                return "/".concat(e).concat(t)
            }
            ))
        }
          , St = 0;
        function Et(s) {
            return Tt(At(Rt(s)))
        }
        function At(s) {
            return Dt(Nt(Lt(s), 8 * s.length))
        }
        function Tt(input) {
            for (var t, e = St ? "0123456789ABCDEF" : "0123456789abcdef", output = "", i = 0; i < input.length; i++)
                t = input.charCodeAt(i),
                output += e.charAt(t >>> 4 & 15) + e.charAt(15 & t);
            return output
        }
        function Rt(input) {
            for (var t, e, output = "", i = -1; ++i < input.length; )
                t = input.charCodeAt(i),
                e = i + 1 < input.length ? input.charCodeAt(i + 1) : 0,
                55296 <= t && t <= 56319 && 56320 <= e && e <= 57343 && (t = 65536 + ((1023 & t) << 10) + (1023 & e),
                i++),
                t <= 127 ? output += String.fromCharCode(t) : t <= 2047 ? output += String.fromCharCode(192 | t >>> 6 & 31, 128 | 63 & t) : t <= 65535 ? output += String.fromCharCode(224 | t >>> 12 & 15, 128 | t >>> 6 & 63, 128 | 63 & t) : t <= 2097151 && (output += String.fromCharCode(240 | t >>> 18 & 7, 128 | t >>> 12 & 63, 128 | t >>> 6 & 63, 128 | 63 & t));
            return output
        }
        function Lt(input) {
            for (var output = Array(input.length >> 2), i = 0; i < output.length; i++)
                output[i] = 0;
            for (i = 0; i < 8 * input.length; i += 8)
                output[i >> 5] |= (255 & input.charCodeAt(i / 8)) << i % 32;
            return output
        }
        function Dt(input) {
            for (var output = "", i = 0; i < 32 * input.length; i += 8)
                output += String.fromCharCode(input[i >> 5] >>> i % 32 & 255);
            return output
        }
        function Nt(t, e) {
            t[e >> 5] |= 128 << e % 32,
            t[14 + (e + 64 >>> 9 << 4)] = e;
            for (var a = 1732584193, b = -271733879, n = -1732584194, r = 271733878, i = 0; i < t.length; i += 16) {
                var o = a
                  , c = b
                  , l = n
                  , f = r;
                a = qt(a, b, n, r, t[i + 0], 7, -680876936),
                r = qt(r, a, b, n, t[i + 1], 12, -389564586),
                n = qt(n, r, a, b, t[i + 2], 17, 606105819),
                b = qt(b, n, r, a, t[i + 3], 22, -1044525330),
                a = qt(a, b, n, r, t[i + 4], 7, -176418897),
                r = qt(r, a, b, n, t[i + 5], 12, 1200080426),
                n = qt(n, r, a, b, t[i + 6], 17, -1473231341),
                b = qt(b, n, r, a, t[i + 7], 22, -45705983),
                a = qt(a, b, n, r, t[i + 8], 7, 1770035416),
                r = qt(r, a, b, n, t[i + 9], 12, -1958414417),
                n = qt(n, r, a, b, t[i + 10], 17, -42063),
                b = qt(b, n, r, a, t[i + 11], 22, -1990404162),
                a = qt(a, b, n, r, t[i + 12], 7, 1804603682),
                r = qt(r, a, b, n, t[i + 13], 12, -40341101),
                n = qt(n, r, a, b, t[i + 14], 17, -1502002290),
                a = Ft(a, b = qt(b, n, r, a, t[i + 15], 22, 1236535329), n, r, t[i + 1], 5, -165796510),
                r = Ft(r, a, b, n, t[i + 6], 9, -1069501632),
                n = Ft(n, r, a, b, t[i + 11], 14, 643717713),
                b = Ft(b, n, r, a, t[i + 0], 20, -373897302),
                a = Ft(a, b, n, r, t[i + 5], 5, -701558691),
                r = Ft(r, a, b, n, t[i + 10], 9, 38016083),
                n = Ft(n, r, a, b, t[i + 15], 14, -660478335),
                b = Ft(b, n, r, a, t[i + 4], 20, -405537848),
                a = Ft(a, b, n, r, t[i + 9], 5, 568446438),
                r = Ft(r, a, b, n, t[i + 14], 9, -1019803690),
                n = Ft(n, r, a, b, t[i + 3], 14, -187363961),
                b = Ft(b, n, r, a, t[i + 8], 20, 1163531501),
                a = Ft(a, b, n, r, t[i + 13], 5, -1444681467),
                r = Ft(r, a, b, n, t[i + 2], 9, -51403784),
                n = Ft(n, r, a, b, t[i + 7], 14, 1735328473),
                a = Ut(a, b = Ft(b, n, r, a, t[i + 12], 20, -1926607734), n, r, t[i + 5], 4, -378558),
                r = Ut(r, a, b, n, t[i + 8], 11, -2022574463),
                n = Ut(n, r, a, b, t[i + 11], 16, 1839030562),
                b = Ut(b, n, r, a, t[i + 14], 23, -35309556),
                a = Ut(a, b, n, r, t[i + 1], 4, -1530992060),
                r = Ut(r, a, b, n, t[i + 4], 11, 1272893353),
                n = Ut(n, r, a, b, t[i + 7], 16, -155497632),
                b = Ut(b, n, r, a, t[i + 10], 23, -1094730640),
                a = Ut(a, b, n, r, t[i + 13], 4, 681279174),
                r = Ut(r, a, b, n, t[i + 0], 11, -358537222),
                n = Ut(n, r, a, b, t[i + 3], 16, -722521979),
                b = Ut(b, n, r, a, t[i + 6], 23, 76029189),
                a = Ut(a, b, n, r, t[i + 9], 4, -640364487),
                r = Ut(r, a, b, n, t[i + 12], 11, -421815835),
                n = Ut(n, r, a, b, t[i + 15], 16, 530742520),
                a = Bt(a, b = Ut(b, n, r, a, t[i + 2], 23, -995338651), n, r, t[i + 0], 6, -198630844),
                r = Bt(r, a, b, n, t[i + 7], 10, 1126891415),
                n = Bt(n, r, a, b, t[i + 14], 15, -1416354905),
                b = Bt(b, n, r, a, t[i + 5], 21, -57434055),
                a = Bt(a, b, n, r, t[i + 12], 6, 1700485571),
                r = Bt(r, a, b, n, t[i + 3], 10, -1894986606),
                n = Bt(n, r, a, b, t[i + 10], 15, -1051523),
                b = Bt(b, n, r, a, t[i + 1], 21, -2054922799),
                a = Bt(a, b, n, r, t[i + 8], 6, 1873313359),
                r = Bt(r, a, b, n, t[i + 15], 10, -30611744),
                n = Bt(n, r, a, b, t[i + 6], 15, -1560198380),
                b = Bt(b, n, r, a, t[i + 13], 21, 1309151649),
                a = Bt(a, b, n, r, t[i + 4], 6, -145523070),
                r = Bt(r, a, b, n, t[i + 11], 10, -1120210379),
                n = Bt(n, r, a, b, t[i + 2], 15, 718787259),
                b = Bt(b, n, r, a, t[i + 9], 21, -343485551),
                a = zt(a, o),
                b = zt(b, c),
                n = zt(n, l),
                r = zt(r, f)
            }
            return Array(a, b, n, r)
        }
        function Mt(q, a, b, t, s, e) {
            return zt((n = zt(zt(a, q), zt(t, e))) << (r = s) | n >>> 32 - r, b);
            var n, r
        }
        function qt(a, b, t, e, n, s, r) {
            return Mt(b & t | ~b & e, a, b, n, s, r)
        }
        function Ft(a, b, t, e, n, s, r) {
            return Mt(b & e | t & ~e, a, b, n, s, r)
        }
        function Ut(a, b, t, e, n, s, r) {
            return Mt(b ^ t ^ e, a, b, n, s, r)
        }
        function Bt(a, b, t, e, n, s, r) {
            return Mt(t ^ (b | ~e), a, b, n, s, r)
        }
        function zt(t, e) {
            var n = (65535 & t) + (65535 & e);
            return (t >> 16) + (e >> 16) + (n >> 16) << 16 | 65535 & n
        }
        var Vt = Et
          , Ht = n(67)
          , Jt = n.n(Ht)
          , Kt = function(t) {
            var e = t.$axios;
            t.store;
            e.onRequest((function(t) {
                var e = t.method;
                "get" === e ? t.params = Qt(t.params) : "post" === e && (t.data = Qt(t.data))
            }
            )),
            e.onResponse((function(t) {
                var data = t.data || {};
                return !data || 0 !== data.code && void 0 !== data.code ? (Jt.a.log("时间：".concat((new Date).toLocaleString(), "，访问接口地址：").concat(t.config.url, "，code：").concat(data.code, "，msg：").concat(data.msg)),
                Promise.reject(data)) : data
            }
            ))
        };
        function Qt() {
            var t = arguments.length > 0 && void 0 !== arguments[0] ? arguments[0] : {}
              , e = {
                app_id: F,
                ts: +new Date,
                platform: "desktop",
                v: 210
            };
            Object.assign(t, e);
            var n = Wt(t);
            return n += "&key=" + U,
            t.sign = Xt(n),
            Object.assign(t, e)
        }
        function Xt(t) {
            var e = Vt(t);
            return e = e.toUpperCase()
        }
        function Wt(t) {
            var e = Object.prototype.toString.call(t)
              , n = Object.keys(t);
            n.sort((function(a, b) {
                return "[object Array]" === e && (a = +a,
                b = +b),
                a < b ? -1 : a > b ? 1 : 0
            }
            ));
            for (var r, param = [], o = 0, c = n; o < c.length; o++) {
                var l = c[o]
                  , data = t[l];
                null == data && (t[l] = data = ""),
                (data || 0 === data) && ("object" === Object(ht.a)(data) && (data = Wt(data)),
                param.push("".concat(l, "=").concat(data)))
            }
            return "[object Object]" === e ? (r = param.join("&"),
            r = "{".concat(r, "}")) : "[object Array]" === e ? (r = param.join(","),
            r = "[".concat(r, "]")) : r = param.join("&"),
            r
        }
        n(90);
        var Gt = function(t) {
            t.app.router.afterEach((function() {
                try {
                    var t = document.getElementById("autoGA");
                    t && document.body.removeChild(t),
                    (t = document.createElement("script")).id = "autoGA";
                    var e = window.location.protocol.split(":")[0];
                    t.src = "https" === e ? "https://zz.bdstatic.com/linksubmit/push.js" : "http://push.zhanzhang.baidu.com/push.js",
                    document.body.appendChild(t)
                } catch (t) {}
            }
            ))
        };
        function Yt(object, t) {
            var e = Object.keys(object);
            if (Object.getOwnPropertySymbols) {
                var n = Object.getOwnPropertySymbols(object);
                t && (n = n.filter((function(t) {
                    return Object.getOwnPropertyDescriptor(object, t).enumerable
                }
                ))),
                e.push.apply(e, n)
            }
            return e
        }
        function Zt(t) {
            for (var i = 1; i < arguments.length; i++) {
                var source = null != arguments[i] ? arguments[i] : {};
                i % 2 ? Yt(Object(source), !0).forEach((function(e) {
                    Object(o.a)(t, e, source[e])
                }
                )) : Object.getOwnPropertyDescriptors ? Object.defineProperties(t, Object.getOwnPropertyDescriptors(source)) : Yt(Object(source)).forEach((function(e) {
                    Object.defineProperty(t, e, Object.getOwnPropertyDescriptor(source, e))
                }
                ))
            }
            return t
        }
        c.a.component(d.a.name, d.a),
        c.a.component(v.a.name, Zt(Zt({}, v.a), {}, {
            render: function(t, e) {
                return v.a._warned || (v.a._warned = !0,
                console.warn("<no-ssr> has been deprecated and will be removed in Nuxt 3, please use <client-only> instead")),
                v.a.render(t, e)
            }
        })),
        c.a.component(P.name, P),
        c.a.component("NChild", P),
        c.a.component(R.name, R),
        Object.defineProperty(c.a.prototype, "$nuxt", {
            get: function() {
                var t = this.$root.$options.$nuxt;
                return t || "undefined" == typeof window ? t : window.$nuxt
            },
            configurable: !0
        }),
        c.a.use(f.a, {
            keyName: "head",
            attribute: "data-n-head",
            ssrAttribute: "data-n-head-ssr",
            tagIDKeyName: "hid"
        });
        var te = {
            name: "page",
            mode: "out-in",
            appear: !1,
            appearClass: "appear",
            appearActiveClass: "appear-active",
            appearToClass: "appear-to"
        }
          , ee = l.a.Store.prototype.registerModule;
        function ne(path, t) {
            var e = arguments.length > 2 && void 0 !== arguments[2] ? arguments[2] : {}
              , n = Array.isArray(path) ? !!path.reduce((function(t, path) {
                return t && t[path]
            }
            ), this.state) : path in this.state;
            return ee.call(this, path, t, Zt({
                preserveState: n
            }, e))
        }
        function re(t) {
            return oe.apply(this, arguments)
        }
        function oe() {
            return (oe = Object(r.a)(regeneratorRuntime.mark((function t(e) {
                var n, o, l, f, h, d, path, m, v = arguments;
                return regeneratorRuntime.wrap((function(t) {
                    for (; ; )
                        switch (t.prev = t.next) {
                        case 0:
                            return m = function(t, e) {
                                if (!t)
                                    throw new Error("inject(key, value) has no key provided");
                                if (void 0 === e)
                                    throw new Error("inject('".concat(t, "', value) has no value provided"));
                                f[t = "$" + t] = e,
                                f.context[t] || (f.context[t] = e),
                                l[t] = f[t];
                                var n = "__nuxt_" + t + "_installed__";
                                c.a[n] || (c.a[n] = !0,
                                c.a.use((function() {
                                    Object.prototype.hasOwnProperty.call(c.a.prototype, t) || Object.defineProperty(c.a.prototype, t, {
                                        get: function() {
                                            return this.$root.$options[t]
                                        }
                                    })
                                }
                                )))
                            }
                            ,
                            n = v.length > 1 && void 0 !== v[1] ? v[1] : {},
                            t.next = 4,
                            k(0, n);
                        case 4:
                            return o = t.sent,
                            (l = ut(e)).$router = o,
                            l.registerModule = ne,
                            f = Zt({
                                head: {
                                    title: "极志愿-2025高考志愿填报模拟系统",
                                    meta: [{
                                        charset: "utf-8"
                                    }, {
                                        name: "viewport",
                                        content: "width=device-width, user-scalable=no, initial-scale=1.0, maximum-scale=1.0, minimum-scale=1.0"
                                    }, {
                                        hid: "keywords",
                                        name: "keywords",
                                        content: "极志愿，志愿填报，高考志愿填报，高考分数线，平行志愿"
                                    }, {
                                        hid: "description",
                                        name: "description",
                                        content: "极志愿，全国高考志愿填报知名品牌！助你查大学专业高考录取分数线、大学排名、智能选大学选专业。"
                                    }],
                                    link: [{
                                        rel: "icon",
                                        type: "image/png",
                                        href: "https://cdn.jizhy.com/res/favicon.png"
                                    }],
                                    script: [{
                                        src: "https://hm.baidu.com/hm.js?2610e5c202b60841b30a62960fbef0ad",
                                        async: !0
                                    }],
                                    style: []
                                },
                                store: l,
                                router: o,
                                nuxt: {
                                    defaultTransition: te,
                                    transitions: [te],
                                    setTransitions: function(t) {
                                        return Array.isArray(t) || (t = [t]),
                                        t = t.map((function(t) {
                                            return t = t ? "string" == typeof t ? Object.assign({}, te, {
                                                name: t
                                            }) : Object.assign({}, te, t) : te
                                        }
                                        )),
                                        this.$options.nuxt.transitions = t,
                                        t
                                    },
                                    err: null,
                                    dateErr: null,
                                    error: function(t) {
                                        t = t || null,
                                        f.context._errored = Boolean(t),
                                        t = t ? Object(w.p)(t) : null;
                                        var n = f.nuxt;
                                        return this && (n = this.nuxt || this.$options.nuxt),
                                        n.dateErr = Date.now(),
                                        n.err = t,
                                        e && (e.nuxt.error = t),
                                        t
                                    }
                                }
                            }, st),
                            l.app = f,
                            h = e ? e.next : function(t) {
                                return f.router.push(t)
                            }
                            ,
                            e ? d = o.resolve(e.url).route : (path = Object(w.f)(o.options.base, o.options.mode),
                            d = o.resolve(path).route),
                            t.next = 14,
                            Object(w.t)(f, {
                                store: l,
                                route: d,
                                next: h,
                                error: f.nuxt.error.bind(f),
                                payload: e ? e.payload : void 0,
                                req: e ? e.req : void 0,
                                res: e ? e.res : void 0,
                                beforeRenderFns: e ? e.beforeRenderFns : void 0,
                                ssrContext: e
                            });
                        case 14:
                            return m("config", n),
                            window.__NUXT__ && window.__NUXT__.state && l.replaceState(window.__NUXT__.state),
                            t.next = 20,
                            It(f.context, m);
                        case 20:
                            return t.next = 23,
                            main(f.context, m);
                        case 23:
                            return t.next = 26,
                            Kt(f.context);
                        case 26:
                            return t.next = 29,
                            Gt(f.context);
                        case 29:
                            return t.next = 32,
                            new Promise((function(t, e) {
                                o.replace(f.context.route.fullPath, t, (function(n) {
                                    if (!n._isRouter)
                                        return e(n);
                                    if (2 !== n.type)
                                        return t();
                                    var c = o.afterEach(function() {
                                        var e = Object(r.a)(regeneratorRuntime.mark((function e(n, r) {
                                            return regeneratorRuntime.wrap((function(e) {
                                                for (; ; )
                                                    switch (e.prev = e.next) {
                                                    case 0:
                                                        return e.next = 3,
                                                        Object(w.j)(n);
                                                    case 3:
                                                        f.context.route = e.sent,
                                                        f.context.params = n.params || {},
                                                        f.context.query = n.query || {},
                                                        c(),
                                                        t();
                                                    case 8:
                                                    case "end":
                                                        return e.stop()
                                                    }
                                            }
                                            ), e)
                                        }
                                        )));
                                        return function(t, n) {
                                            return e.apply(this, arguments)
                                        }
                                    }())
                                }
                                ))
                            }
                            ));
                        case 32:
                            return t.abrupt("return", {
                                store: l,
                                app: f,
                                router: o
                            });
                        case 33:
                        case "end":
                            return t.stop()
                        }
                }
                ), t)
            }
            )))).apply(this, arguments)
        }
    }});

function jiami(){
	var t = nnn("_23");
	t.
}