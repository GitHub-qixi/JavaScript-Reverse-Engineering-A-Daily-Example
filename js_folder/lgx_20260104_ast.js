const fs = require("fs");//文件读写
const parse = require("@babel/parser"); //解析为ast
const traverse = require('@babel/traverse').default;//遍历节点
const t = require('@babel/types');//类型
const generator = require('@babel/generator').default;//ast解析为代码


//读取js文件
const jscode = fs.readFileSync(
    './Lj.js', {
        encoding: 'utf-8'
    }
);
let ast = parse.parse(jscode);//js转ast
function replaceWhile(path) {
    // 反控制流平坦化
    var node = path.node;//路径节点
    // 判断是否是目标节点
    if (!(t.isBooleanLiteral(node.test) || t.isUnaryExpression(node.test)))
        // 如果while中不为true或!![]
        return;
    if (!(node.test.prefix || node.test.value))
        // 如果while中的值不为true
        return;
    if (!t.isBlockStatement(node.body))
        return;
    var body = node.body.body;
    if (!t.isSwitchStatement(body[0]) || !t.isMemberExpression(body[0].discriminant) || !t.isBreakStatement(body[1]))
        return;

    // 获取数组名及自增变量名
    var swithStm = body[0];
    var arrName = swithStm.discriminant.object.name;
    var argName = swithStm.discriminant.property.argument.name
    let arr = [];

    // 找到path节点的前一个兄弟节点，即数组所在的节点，然后获取数组
    let all_presibling = path.getAllPrevSiblings();
    // console.log(all_presibling)
    all_presibling.forEach(pre_path => {
        const {declarations} = pre_path.node;
        let {id, init} = declarations[0]
        if (arrName == id.name) {
            // 数组节点
            arr = init.callee.object.value.split('|');
            pre_path.remove()
        }
        if (argName == id.name) {
            // 自增变量节点
            pre_path.remove()
        }
    })

    // SwitchCase节点集合
    var caseList = swithStm.cases;
    // 存放按正确顺序取出的case节点
    var resultBody = [];
    arr.map(targetIdx => {
        var targetBody = caseList[targetIdx].consequent;
        // 删除ContinueStatement块(continue语句)
        if (t.isContinueStatement(targetBody[targetBody.length-1]))
            targetBody.pop();
        resultBody = resultBody.concat(targetBody)
    });
    path.replaceInline(resultBody);
}
traverse(ast, {WhileStatement: {exit: [replaceWhile]},});   // 反控制流平坦化

let {code} = generator(ast,opts = {jsescOption:{"minimal":true}})
//文件保存
fs.writeFile('./demoNew.js', code, (err) => {
});
