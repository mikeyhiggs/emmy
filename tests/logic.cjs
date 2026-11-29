// Pure logic checks without a browser. UI is not tested here.
const fs=require('fs'), vm=require('vm'), assert=require('assert');
const node=()=>({style:{setProperty(){}},classList:{toggle(){}},addEventListener(){},querySelectorAll(){return []}});
const elements=new Map();
const document={getElementById(id){if(!elements.has(id))elements.set(id,node());return elements.get(id)},documentElement:node(),createElement(){return {getContext(){return {measureText(s){return {width:s.length*12}}}}}},addEventListener(){},querySelectorAll(){return []}};
const context={document,window:{addEventListener(){}},localStorage:{getItem(){return null},setItem(){}},console,crypto:require('crypto').webcrypto,setTimeout,clearTimeout,setInterval,clearInterval};vm.createContext(context);
let src=fs.readFileSync('static/app.js','utf8').split('(async()=>{try{const items=')[0];
vm.runInContext(fs.readFileSync('static/toolkit.js','utf8')+'\n'+fs.readFileSync('static/teaching.js','utf8')+'\n'+src,context);
const test=(s)=>vm.runInContext(s,context);
assert.equal(test("answer({shape:'trapezium',params:{a:6,b:10,c:4},unit:'cm'})"),'32 cm²');
assert.equal(test("answer({shape:'triangle',params:{a:6,b:8}})"),'24 cm²');
assert.equal(test("validateDiagram({shape:'trapezium',params:{a:6,b:10,c:4,offset:.5}})"),true);
assert.equal(test("validateDiagram({shape:'trapezium',params:{a:10,b:10,c:4,offset:.5}})"),false);
assert.equal(test("validateDiagram({shape:'sector',params:{a:5,b:400}})"),false);
assert.equal(test("validateDiagram({shape:'numberline',params:{a:0,b:100,c:1}})"),false);
assert.equal(test("(()=>{let d=dupSlide(demo().slides[1]);return d.blocks.filter(x=>x.answerOnly).every(x=>d.blocks.some(y=>y.id===x.sourceDiagram))})()"),true);
assert.equal(test("(()=>{lesson=demo();return svg(lesson.slides[1]).includes('Answer:')})()"),false);
assert.equal(test("svg(lesson.slides[1],{showAnswers:true}).includes('Answer:')"),true);
assert.equal(test("validProject(demo())"),true);
for(const name of ['rectangle','triangle','parallelogram','trapezium','circle','sector','numberline','axes'])assert.equal(test(`diagram({shape:'${name}',params:shapeDefaults['${name}']}).includes('NaN')`),false);
console.log('PASS: diagram validation, area answers, duplicate answer links, answer visibility, demo project, SVG diagram generation');
for(const name of test('Object.keys(extraShapes)')){
 assert.equal(test(`validateDiagram({shape:'${name}',params:shapeDefaults['${name}']})`),true,name);
 assert.equal(test(`diagram({shape:'${name}',params:shapeDefaults['${name}']}).includes('NaN')`),false,name);
 assert.equal(test(`diagram({shape:'${name}',params:shapeDefaults['${name}']}).includes('Infinity')`),false,name);
}
assert.equal(test("answer({shape:'cuboid',params:{a:8,b:5,c:4}})"),'160 cm³');
assert.equal(test("answer({shape:'cylinder',params:{a:3,b:8}})"),'72π cm³');
assert.equal(test("answer({shape:'righttriangle',params:{a:3,b:4}})"),'5 cm (rounded if needed)');
assert.equal(test("answer({shape:'boxplot',params:{a:2,b:5,c:8,d:12,e:16}})"),'IQR = 7');
assert.equal(test("answer({shape:'tree',params:{a:.4,b:.6,c:.3}})"),'P(A and B) = 0.24');
assert.equal(test("validateDiagram({shape:'tree',params:{a:1.5,b:.6,c:.3}})"),false);
assert.equal(test("validateDiagram({shape:'boxplot',params:{a:2,b:8,c:5,d:12,e:16}})"),false);
for(const key of test('Object.values(topics).flatMap(g=>Object.keys(g.items))')){
 const qs=test(`examples('${key}',0,8)`);assert.equal(qs.length,8,key);assert.equal(new Set(qs.map(q=>JSON.stringify([q.question,q.params]))).size,8,key);
 assert(qs.every(q=>q.answer&&!/NaN|Infinity|PLACEHOLDER/.test(q.answer)),key);
 assert(test(`examples('${key}',0,8).every(q=>!q.shape||validateDiagram({shape:q.shape,params:q.params}))`),key);
 for(const type of ['pair','donow','whiteboard','ido']){
  assert(test(`(()=>{let p=newLesson();p.slides=makeSequence('${key}',0,8,'${type}','all',60);return validProject(p)&&p.slides.every(s=>s.blocks.every(b=>b.x>=0&&b.y>=0&&b.x+b.w<=960&&b.y+b.h<=540&&b.h>0))})()`),key+' '+type);
 }
}
console.log('PASS: 19 added figures, 37 topic recipes (all eight variants), generated sequences and linked answers');
for(const key of test('Object.keys(misconceptionBank)')){
 for(let n=0;n<8;n++){
  const q=test(`misconception('${key}',${n})`);assert.equal(new Set([q.wrong,q.correct,q.distractor]).size,3,key+' '+n);
  assert(q.reason&&q.question);assert(!q.shape||test(`validateDiagram({shape:'${q.shape}',params:${JSON.stringify(q.params)}})`),key);
  for(const style of ['spot','hinge'])assert(test(`(()=>{let s=misconceptionSlide('${key}',${n},'${style}',60);return s.blocks.filter(b=>b.answerOnly).length===1&&!svg(s).includes('Correct answer:')&&svg(s,{showAnswers:true}).includes('Correct')&&s.blocks.every(b=>b.x+b.w<=960&&b.y+b.h<=540)})()`),key+' '+style);
 }
}
for(const key of test('Object.values(topics).flatMap(g=>Object.keys(g.items))')){
 assert(test(`(()=>{let s=makeSequence('${key}',0,3,'pair','all',60)[1],before=JSON.stringify(s),d=liveVariation(s);return d&&JSON.stringify(s)===before&&d.id!==s.id&&d.blocks.filter(b=>b.panel===0).every((b,i)=>b.text===s.blocks.filter(x=>x.panel===0)[i].text&&JSON.stringify(b.params)===JSON.stringify(s.blocks.filter(x=>x.panel===0)[i].params))&&d.blocks.find(b=>b.panel===1&&b.recipeRole==='question').recipe.n===2&&d.blocks.find(b=>b.panel===1&&b.recipeRole==='answer').text==='Answer: '+topicRecipe('${key}')[1](2).answer&&d.blocks.filter(b=>b.sourceDiagram).every(b=>d.blocks.some(x=>x.id===b.sourceDiagram))})()`),key);
}
assert(test(`(()=>{let s=demo().slides[1],d=liveVariation(s);return d&&d.blocks.find(b=>b.panel===1&&b.kind==='diagram').params.c===5&&d.blocks.find(b=>b.panel===1&&b.answerOnly).text==='Answer: 45 cm²'})()`));
assert(test(`(()=>{let s=makeSequence('expand',0,2,'pair','none',0)[1];s.blocks.find(b=>b.panel===1&&b.recipeRole==='question').text='Edited';return liveVariation(s)===null})()`));
console.log('PASS: 120 misconception variants, both activity layouts, 37 live recipe variations, legacy trapezium variation, edit guard');

assert(test(`(()=>{let b={shape:'triangle',params:{a:6,b:8,offset:.5},unit:'cm'},original=answer(b);rotateBlock(b,90);return rotationOf(b)===90&&answer(b)===original&&rotatedDiagram(b).includes('rotate(-90')&&rotatedDiagram(b).includes('rotate(90 160 115)')})()`));
assert(test(`(()=>{let b={shape:'histogram',params:shapeDefaults.histogram,rotation:90};return rotationOf(b)===0})()`));
assert(test(`(()=>{let s=makeSequence('triangle',0,2,'whiteboard','none',60)[0],b=s.blocks.find(x=>x.kind==='diagram');return b.h>=340&&b.w>=450&&b.x+b.w<=540&&b.y+b.h<=s.blocks.find(x=>x.answerOnly).y})()`));
console.log('PASS: rotation invariance, upright labels, no chart rotation, larger whiteboard figures');

assert(test(`(()=>{let s=generatedSlide('ido',examples('triangle',0,1),false),b=s.blocks.find(x=>x.kind==='diagram');return b.x+b.w<=540&&b.figureAlign==='left'&&b.h>=300&&diagramSVG(b).includes('xMinYMid')})()`));
assert(test(`(()=>{let s=generatedSlide('pair',examples('triangle',0,2),false),[a,b]=s.blocks.filter(x=>x.kind==='diagram');return a.w< b.w&&a.x+a.w<430&&b.x+b.w<=934})()`));
assert(test(`(()=>{let s=generatedSlide('whiteboard',examples('triangle',0,1),false),b=s.blocks.find(x=>x.kind==='diagram');return fitDiagram(b,s)&&b.w>750&&b.figureAlign==='center'&&fitDiagram(b,s,true)&&b.w<500&&b.figureAlign==='left'})()`));
assert(test(`(()=>{let s=slide('ido'),b=block('diagram',{panel:0,shape:'triangle',params:shapeDefaults.triangle});place(b,s);return b.x+b.w<=540&&b.figureAlign==='left'})()`));
assert(test(`(()=>{ink={slide:[1]};scratchInk={slide:[2]};scratch=true;let ok=teachingInk().slide[0]===2;scratch=false;return ok&&teachingInk().slide[0]===1})()`));
console.log('PASS: left-hand modelling area, full-panel option, paired layout, manual insertion, separate scratch ink');
for(const name of test('[...solidShapes]')){
 const result=test(`(()=>{let b={shape:'${name}',params:shapeDefaults['${name}'],unit:'cm'},a=answer(b),d=diagram(b);return [0,45,90,180,270,359].every(yaw=>[-85,-30,0,25,85].every(pitch=>{let v={...b,yaw,pitch};return !/NaN|Infinity/.test(diagram(v))&&answer(v)===a&&diagram(v).length>20}))})()`);
 assert(result,name);
}
console.log('PASS: 150 3D angle combinations; all solid answers invariant');
