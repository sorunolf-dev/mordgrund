else RM={isolated:true,async join(name){
  const code=name.slice(5);
  let token,role,state,callback,closed=false,timer,previous='',offline=false;
  async function send(action){
    const response=await fetch('/duel',{method:'POST',headers:{'Content-Type':'application/json'},
      body:JSON.stringify({action,code,role,token,p:state}),signal:AbortSignal.timeout(5000)});
    if(!response.ok)throw Object.assign(Error('Duel unavailable'),{status:response.status});
    return response.json();
  }
  function notice(message){
    let el=$('networkStatus');
    if(!el){
      el=document.createElement('div');el.id='networkStatus';el.setAttribute('role','status');
      el.style='position:fixed;top:0;left:0;right:0;background:#ffcf53;color:#18242b;text-align:center;z-index:9999';
      document.body.append(el);
    }
    el.textContent=message;
  }
  async function poll(){
    if(closed)return;
    try{
      const {peer,connected}=await send('sync');
      if(closed)return;
      notice(peer&&!connected?'Gegner offline · Platz für 2 Minuten reserviert':'');
      offline=false;
      const key=JSON.stringify(peer||null);
      if(previous!==key){
        previous=key;
        callback?.({peers:peer?[{kind:'viewer',presence:peer,isMe:false}]:[]});
      }
    }catch(error){
      if(closed)return;
      if([400,403,409].includes(error.status)){
        onlineLeave();load(ci);
        $('card').innerHTML='<h2>Duell beendet</h2><p>Der Raum ist geschlossen oder abgelaufen.</p><button id="cl">Schließen</button>';
        $('ov').classList.add('on');$('cl').onclick=()=>$('ov').classList.remove('on');return;
      }
      offline=true;notice('Verbindung unterbrochen · Neuer Versuch …');
    }
    if(!closed)timer=setTimeout(poll,offline?2000:800);
  }
  return {
    async presence(patch){
      if(closed)return;
      state={...state,...patch};
      if(!token){role=state.role;token=(await send('join')).token}
    },
    onPeers(cb){callback=cb;poll();return ()=>{callback=null}},
    async leave(){closed=true;clearTimeout(timer);notice('');if(token)await send('leave')}
  };
}};
