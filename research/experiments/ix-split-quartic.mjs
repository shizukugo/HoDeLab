// Exact split-plane period Hessians mod 1,000,003. No dependencies.
const p = 1000003;
const mod = x => (x%p+p)%p;
function pow(a,n){let y=1;while(n){if(n%2)y=y*a%p;a=a*a%p;n>>=1}return y}
function inv(a){if(!mod(a))throw Error('bad reduction');return pow(mod(a),p-2)}
const row = (n,f) => Array.from({length:n},(_,i)=>f(i));
const pairs = n=>row(n,i=>row(n-i-1,j=>[i,i+1+j])).flat();
function rng(seed){return n=>{seed=seed*48271%2147483647;return seed%n}}
const forms = (next,n)=>row(n,()=>row(4,()=>next(97)+1));
function factors(rows){
  const a=rows.map(v=>[...v]); let d=1;
  for(let i=0;i<4;i++){
    const k=a.findIndex((v,j)=>j>=i&&v[i]);if(k<0)throw Error('singular');
    if(i!==k){[a[i],a[k]]=[a[k],a[i]];d=-d}
    const z=a[i][i],u=inv(z);d=mod(d*z);for(let j=i;j<5;j++)a[i][j]=a[i][j]*u%p;
    for(let j=0;j<4;j++)if(i!==j){const t=a[j][i];for(let r=i;r<5;r++)a[j][r]=mod(a[j][r]-t*a[i][r])}
  }
  return [a.map(v=>mod(-v[4])).concat(1),d]
}
function residual(L,x,i,j){
  return L.reduce((z,l,k)=>k===i||k===j?z:mod(z*mod(l.reduce((a,b,i)=>a+b*x[i],0))),1)
}
function mons(n,k){return k===0?[[]]:row(n,i=>mons(n-i,k-1).map(v=>[i,...v.map(j=>i+j)])).flat()}
function rank(A){
  let r=0;
  for(let c=0;c<A[0].length;c++){
    let i=r;while(i<A.length&&!mod(A[i][c]))i++;if(i===A.length)continue;
    const x=A[i];A[i]=A[r];A[r]=x;const b=inv(x[c]);
    for(let j=c;j<x.length;j++)x[j]=mod(x[j]*b);
    for(i=r+1;i<A.length;i++){
      const y=A[i],t=mod(y[c]);if(t)for(let j=c;j<y.length;j++)y[j]=(y[j]-t*x[j])%p;
    }
    r++;
  }
  return r;
}
for(let n=2;n*n<=p;n++)if(p%n===0)throw Error('composite modulus');
const omega=pow(2,(p-1)/6);if(mod(omega*omega-omega+1))throw Error('sixth root');
function solve(A,b){ // RREF, nullspace or simultaneous RHS
 const n=A[0].length, m=A.length, piv=[];
 const B=A.map((v,i)=>b?v.concat(b[i]):v.slice());let r=0;
 for(let c=0;c<n&&r<m;c++){
    let i=r;while(i<m&&!B[i][c])i++;if(i===m)continue;
    const x=B[i];B[i]=B[r];B[r]=x;const u=inv(x[c]);
    for(let j=c;j<x.length;j++)x[j]=mod(x[j]*u);
    for(i=0;i<m;i++)if(i!==r){const y=B[i],t=y[c];if(t)for(let j=c;j<y.length;j++)y[j]=mod(y[j]-t*x[j])}
    r++;piv.push(c);
 }
 if(b){for(const v of B.slice(r))if(v.slice(n).some(z=>z))throw Error('inconsistent');return row(n,i=>piv.includes(i)?B[piv.indexOf(i)].slice(n):b[0].map(()=>0))}
 return row(n,c=>c).filter(c=>!piv.includes(c)).map(c=>{const v=Array(n).fill(0);v[c]=1;piv.forEach((k,i)=>v[k]=mod(-B[i][c]));return v});
}
const d=6,rand=rng(247),L=forms(rand,d),M=forms(rand,d),coeff=rng(9983);
const C=row(d,i=>row(d,j=>row(d,k=>i===d-1||j===d-1||k===d-1?0:coeff(101)-50)));

const trans=A=>row(A[0].length,j=>A.map(v=>v[j]));
const dot=(a,b)=>mod(a.reduce((s,v,i)=>s+v*b[i],0));
const mm=(A,B)=>{const D=trans(B);return A.map(r=>D.map(s=>dot(r,s)))};
const red=A=>A.map(r=>r.map(mod)),key=u=>u.slice().sort().join('');
const tL=L.map(v=>[...v,rand(97)+1]),tM=M.map(v=>[...v,rand(97)+1]);
const basis=k=>row(k+1,s=>mons(4,6-k).map(u=>[s,u])).flat();
const exps=row(6,i=>pow(omega,i)),Bs=row(5,basis),nodes=[];
const hess=(b,c)=>Bs[b].map(()=>Bs[c].map(()=>0));
const blocks=[[0,4],[3,1],[2,2],[1,2],[1,1]].map(([b,c])=>[b,c,hess(b,c)]);
for(const [i,a] of pairs(d))for(const [j,b] of pairs(d)){
 const [x,D]=factors([tL[i],tM[j],tL[a],tM[b]]);
 const den=mod(mod(D*residual(tL,x,i,a))*residual(tM,x,j,b)),u=inv(den);
 const weights=exps.map((z,k)=>mod(mod(u*z)*(C[i][j][k]-C[a][j][k]-C[i][b][k]+C[a][b][k])));
 const λ=row(17,m=>dot(weights,exps.map(z=>pow(z,m))));
 const μ=λ.map((z,m)=>mod(mod((m-5)*z)*inv(18)));
 const ν=λ.map((z,m)=>mod(mod((m-5)*(m-11)*z)*inv(432)));
 const V=Bs.map(B=>B.map(([s,v])=>v.reduce((a,i)=>mod(a*x[i]),1)));
 nodes.push({x,V,μ,ν});
 for(const [l,r,A] of blocks)for(let m=0;m<A.length;m++)for(let n=0;n<A[m].length;n++)A[m][n]+=mod(V[l][m]*V[r][n])*λ[Bs[l][m][0]+Bs[r][n][0]];
}
const [H04,H31,H,mid,low]=blocks.map(t=>red(t[2])),K=solve(H04),J=solve(H31);
const XX=mons(4,2),sq=v=>v[0]===v[1]?1:2,T=Bs[1],U=Bs[2],B=Bs[4];
const R=U.map(()=>XX.map(()=>0)),P=XX.map(()=>XX.map(()=>0)),quad=T.map(()=>XX.map(()=>0));
const conv=(f,g)=>row(f.length+g.length-1,a=>mod(f.reduce((s,v,k)=>s+v*(g[a-k]||0),0)));
// Tangent to the third product: all binary quintics times an external linear form.
const off=T.map(()=>row(4*24,()=>0));
for(const {x,V,μ,ν} of nodes){
 const X=K.map(v=>row(5,s=>mod(B.reduce((q,[k],b)=>q+(s===k?v[b]*V[4][b]:0),0))));
 const Z=XX.map(v=>conv(X[v[0]],X[v[1]]).map(y=>mod(sq(v)*y)));
 for(let i=0;i<U.length;i++)for(let j=0;j<10;j++)R[i][j]+=V[2][i]*dot(Z[j],μ.slice(U[i][0]));
 for(let i=0;i<10;i++)for(let j=0;j<10;j++)P[i][j]+=dot(Z[i],Z[j].map((_,q)=>dot(Z[j],ν.slice(q))));
 for(let e=0;e<T.length;e++){
   const s=T[e][0];
   Z.forEach((r,h)=>quad[e][h]+=V[1][e]*dot(r,μ.slice(s)));
   for(let h=0;h<4;h++)for(let j=0;j<6;j++){
      const c=mod(-3*dot(X[h],μ.slice(s+j)));
      for(let q=0;q<4;q++)off[e][24*h+4*j+q]+=mod(V[1][e]*x[q])*c;
   }
 }
}
const toJ=mm(J,mid),LL=mm(mm(J,low),trans(J));
const Big=H.map((v,i)=>v.concat(toJ.map(s=>s[i]))).concat(toJ.map((v,i)=>v.concat(LL[i])));
const rhs=red(R).concat(mm(J,red(quad)));
const OffJ=mm(J,red(off));
function check(name, values, expected){
 if(String(values)!==String(expected))throw Error(name+': '+values);
 console.log(name,...values);
}
check('blocks',[H04,H31,H,Big,OffJ].map(A=>rank(A.map(v=>v.slice()))),[46,80,105,113,8]);

function quartic(Z,r){
 const V=solve(Z,r),F={};
 for(let i=0;i<10;i++)for(let j=0;j<10;j++){
  const k=key([...XX[i],...XX[j]]);F[k]=mod((F[k]||0)+4*P[i][j]-9*V.reduce((s,v,h)=>s+v[j]*r[h][i],0));
 }
 return F;
}
function mac(n,m,g){
 const labels=mons(n,m),where=new Map(labels.map((v,i)=>[key(v),i])),rows=[];
 for(let h=0;h<n;h++)for(let t of mons(n,m-3)){
    const v=labels.map(()=>0);
    for(const [u,c] of Object.entries(g))for(let j=0;j<4;j++)if(+u[j]===h)v[where.get(key([...t,...u.slice(0,j),...u.slice(j+1)]))]+=c;
    rows.push(v.map(mod));
 }
 return [m,labels.length,rank(rows)];
}

check('quartics',[...mac(4,9,quartic(H,red(R))),...mac(4,9,quartic(Big,rhs))],[9,220,220,9,220,220]);
// Double kernel selects a basis of the row space, not a second quotient.
const sub=trans(solve(solve(OffJ)));
function tangent(m){
 const monsM=mons(4,m),where=new Map(monsM.map((v,i)=>[key(v),i])),rows=[];
 for(let j=0;j<24;j++)for(let t of mons(4,m-1)){
   const v=row(8*monsM.length,()=>0);
   for(let h=0;h<4;h++)for(let i=0;i<8;i++)v[8*where.get(key([...t,h]))+i]=sub[24*h+j][i];
   rows.push(v);
 }
 return [m,8*monsM.length,rank(rows)];
}
check('bilinear',tangent(3),[3,160,160]);

// Leading external cofactor dimensions: quintics and their linear multiples.
const trial=row(96,()=>row(4,()=>rand(97)+1));
const Cof=trial.map(x=>[L,M].flatMap(F=>row(6,i=>residual(F,x,i,i))));
check('external',[rank(Cof.map((r,i)=>r.flatMap(a=>trial[i].map(b=>mod(a*b))))),rank(Cof)],[38,12]);
