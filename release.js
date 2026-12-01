'use strict';
// A per-opening, same-origin message channel; no lesson or image is persisted.
let visualChannel=null;
$('exploreLink').addEventListener('click',()=>{
 if(!('BroadcastChannel' in window))return;
 const token=uid(),targetLesson=lesson,target=active(),targetPanel=panel;
 visualChannel?.close();const channel=new BroadcastChannel('emmy-visual-'+token);visualChannel=channel;
 const url=new URL('./explore.html',document.baseURI);url.searchParams.set('channel',token);url.searchParams.set('slide',String(current+1));$('exploreLink').href=url.href;
 const done=new Set();channel.onmessage=e=>{const d=e.data;if(!d||d.type!=='visual'||typeof d.id!=='string'||done.has(d.id))return;
 let error='';if(mode)error='Exit Teach mode before inserting a visual.';else if(lesson!==targetLesson||!lesson.slides.includes(target))error='The original lesson or slide is no longer open.';else if(!embeddedImage(d.src)||d.src.length>8000000)error='The diagram could not be imported.';
 if(error){channel.postMessage({type:'ack',id:d.id,error});return;}
 const net=EmmyNets.clean(d.net);const b=block('image',{src:d.src,panel:targetPanel,...(net?{net}:{})});place(b,target);target.blocks.push(b);if(target.autoArrange)autoLayoutSlide(target);if(active()===target){selected=b.id;renderAll()}else renderList();changed();done.add(d.id);channel.postMessage({type:'ack',id:d.id,slide:lesson.slides.indexOf(target)+1});toast('Visual added to slide '+(lesson.slides.indexOf(target)+1));
 };
});
