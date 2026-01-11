import { parse } from "@babel/parser";
import generator from '@babel/generator';
import traverse from '@babel/traverse';
import fs from "fs";
import * as types from "@babel/types";

const generate = generator.default;
const tra = traverse.default;

/*
* 练习1
* */
// console.log("你好");
//
// const code = fs.readFileSync("../js_folder/lgx_20260106_ast练习.js", "utf-8");
// const ast = parse(code);
// tra(ast,{
//     enter(path){
//         let node = path.node;
//         if(node.type==="NumericLiteral"&&node.value===3){
//             node.value=5;
//         }
//         if(node.type==="StringLiteral"&&node.value==="hello"){
//             node.value ="Hi";
//         }
//     },
//
//
//
//
//
//
//
//
//
//
// })
// const { code: output } = generate(ast);
// console.log(output);


/*
* 练习2
* */
let code = fs.readFileSync('../js_folder/lgx_20260107_ast练习2.js','utf-8');
let ast = parse(code);
tra(ast,{
    "UnaryExpression|BinaryExpression|ConditionalExpression|CallExpression":(path)=>{
        const {confident,value} = path.evaluate();
        if(value==Infinity||value==-Infinity) return;
        confident&&path.replaceWith(types.valueToNode(value));
    }
})

const {code:output} = generate(ast);
console.log(output);