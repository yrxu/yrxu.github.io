"use strict";
const menu=document.querySelector(".menu-toggle"),nav=document.querySelector("#main-nav");
menu?.addEventListener("click",()=>{const open=menu.getAttribute("aria-expanded")!=="true";menu.setAttribute("aria-expanded",String(open));nav.classList.toggle("is-open",open)});
nav?.addEventListener("click",event=>{if(event.target.closest("a")){nav.classList.remove("is-open");menu?.setAttribute("aria-expanded","false")}});
document.addEventListener("keydown",event=>{if(event.key==="Escape"&&nav?.classList.contains("is-open")){nav.classList.remove("is-open");menu.setAttribute("aria-expanded","false");menu.focus()}});
const filters=[...document.querySelectorAll("[data-filter]")],studies=[...document.querySelectorAll(".study")];
function filterStudies(topic){for(const b of filters)b.setAttribute("aria-pressed",String(b.dataset.filter===topic));let count=0;for(const study of studies){study.hidden=topic!=="all"&&study.dataset.topic!==topic;if(!study.hidden)count++}const status=document.getElementById("study-count");if(status)status.textContent=count+" selected "+(count===1?"project":"projects")}
for(const filter of filters)filter.addEventListener("click",()=>filterStudies(filter.dataset.filter));
window.addEventListener("hashchange",()=>{const target=document.getElementById(location.hash.slice(1));if(target?.classList.contains("study")){filterStudies("all");target.scrollIntoView({behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"instant":"smooth",block:"start"})}});
const dialog=document.getElementById("figure-dialog");
for(const link of document.querySelectorAll("[data-figure]"))link.addEventListener("click",event=>{if(!dialog?.showModal)return;event.preventDefault();const im=document.getElementById("dialog-image");im.src=link.href;im.alt=link.querySelector("img").alt;document.getElementById("dialog-caption").textContent=link.dataset.caption;const source=document.getElementById("dialog-source");source.href=link.dataset.source;source.textContent=link.dataset.credit;dialog.showModal()});
dialog?.querySelector(".dialog-close").addEventListener("click",()=>dialog.close());
dialog?.addEventListener("click",event=>{if(event.target===dialog){const b=dialog.getBoundingClientRect();if(event.clientX<b.left||event.clientX>b.right||event.clientY<b.top||event.clientY>b.bottom)dialog.close()}});
