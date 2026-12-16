const API_BASE = '/api';
const money = value => new Intl.NumberFormat('en-IN',{style:'currency',currency:'INR',maximumFractionDigits:0}).format(value);
const getToken = () => localStorage.getItem('scentstore_token');
async function api(path, options={}) {
  const headers={'Content-Type':'application/json',...(options.headers||{})};
  if(getToken()) headers.Authorization=`Bearer ${getToken()}`;
  const response=await fetch(`${API_BASE}${path}`,{...options,headers});
  const data=await response.json().catch(()=>({message:'Unexpected server response'}));
  if(!response.ok) throw new Error(data.message||'Request failed');
  return data;
}
function updateNav(){const count=JSON.parse(localStorage.getItem('scentstore_cart_count')||'0');document.querySelectorAll('#cart-count').forEach(e=>e.textContent=count);const nav=document.getElementById('nav-auth');if(nav&&getToken())nav.innerHTML='<button class="link-button" onclick="logout()">Logout</button>'}
function logout(){localStorage.removeItem('scentstore_token');location.href='/'}
async function addToCart(productId){try{await api('/cart/items',{method:'POST',body:JSON.stringify({product_id:productId,quantity:1})});const n=Number(localStorage.getItem('scentstore_cart_count')||0)+1;localStorage.setItem('scentstore_cart_count',n);updateNav();alert('Added to cart');}catch(e){if(!getToken())location.href='/login.html';else alert(e.message)}}
document.addEventListener('DOMContentLoaded',updateNav);
