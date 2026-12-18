/* Experimental adapter. Not loaded by the production game.
 * Requires database.rules.v2.candidate.json in an isolated test project.
 */
export async function joinDuelV2(db, uid, code, role, initial) {
  if (typeof uid !== 'string' || !uid || typeof code !== 'string' || !/^[a-z0-9]{8}$/.test(code) || !["h","g"].includes(role)) throw new Error("Invalid admission");
  if (!initial || typeof initial.nm !== "string" || !initial.nm.trim() || initial.nm.length > 16) throw new Error("Invalid player name");
  const room = db.ref("duels_v2/" + code);
  const slot = room.child(role);
  let closed = false, listener = null, presence = {...initial, role};
  let pending = Promise.resolve(), leaving = null;
  const connection = db.ref('.info/connected');
  let connectionListener = null;
  const enqueue = task => { const result = pending.then(task); pending = result.catch(()=>{}); return result; };
  // Rules enforce ownership atomically on the server. No pre-admission read.
  await slot.set({uid, presence});
  try {
    await slot.onDisconnect().remove();
  } catch (error) {
    await slot.remove().catch(()=>{});
    throw error;
  }
  // Report connectivity without silently reclaiming a potentially reassigned slot.
  return {
    onConnection(callback) {
      if(closed)throw new Error("Room closed");
      if(connectionListener)connection.off("value",connectionListener);
      const subscribed=connection.on("value",snapshot=>{if(!closed)callback(snapshot.val()===true)});
      connectionListener=subscribed;
      return ()=>{connection.off("value",subscribed);if(connectionListener===subscribed)connectionListener=null};
    },
    async presence(patch) {
      if (closed) throw new Error("Room closed");
      return enqueue(async()=>{
      if (closed) throw new Error("Room closed");
      const next = {...presence,...patch,role};
      for (const key of Object.keys(next)) if (next[key] === null) delete next[key];
      await slot.set({uid,presence:next});
      presence = next;
      });
    },
    onPeers(callback, onError) {
      if (closed) throw new Error("Room closed");
      if (listener) room.off("value",listener);
      listener = room.on("value", snapshot => {
        if (closed) return;
        const value = snapshot.val() || {};
        callback({peers:["h","g"].filter(k=>value[k]).map(k=>({
          peer:value[k].uid,isMe:value[k].uid===uid,kind:"viewer",presence:value[k].presence
        }))});
      },onError);
      const subscribed = listener;
      return ()=>{room.off("value",subscribed);if(listener===subscribed)listener=null};
    },
    leave() {
      if(leaving)return leaving;
      closed=true;
      if(connectionListener)connection.off("value",connectionListener);
      connectionListener=null;
      if(listener)room.off("value",listener);
      listener=null;
      leaving=(async()=>{
        await pending;
        await slot.remove();
        await slot.onDisconnect().cancel();
      })().catch(error=>{leaving=null;throw error});
      return leaving;
    }
  };
}
