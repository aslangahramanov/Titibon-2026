document.addEventListener("DOMContentLoaded", function () {

  /* CSRF TOKEN */
  function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== "") {
      const cookies = document.cookie.split(";");
      for (let i = 0; i < cookies.length; i++) {
        const cookie = cookies[i].trim();
        if (cookie.substring(0, name.length + 1) === (name + "=")) {
          cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
          break;
        }
      }
    }
    return cookieValue;
  }

  const csrfToken = getCookie("csrftoken");



  /* ===============================
     WISHLIST
  =============================== */

  document.querySelectorAll(".wishlist-btn").forEach(button => {

    button.addEventListener("click", function (e) {

      e.preventDefault();

      const productId = this.dataset.productId;
      const icon = this.querySelector("i");

      fetch(this.dataset.url, {
        method: "POST",
        headers: {
          "Content-Type": "application/x-www-form-urlencoded",
          "X-CSRFToken": csrfToken
        },
        body: new URLSearchParams({
          product_id: productId
        })
      })
      .then(res => res.json())
      .then(data => {

        if (data.status === "added") {
          toastr.success("Məhsul əlavə olundu");
          icon.classList.remove("fa-regular");
          icon.classList.add("fa-solid","text-danger");
        }

        if (data.status === "removed") {
          toastr.error("Məhsul çıxarıldı");
          icon.classList.remove("fa-solid","text-danger");
          icon.classList.add("fa-regular");
        }

      });

    });

  });



  /* ===============================
     ADD TO CART (PRODUCT PAGE)
  =============================== */

  const cartBtn = document.querySelector(".add-to-cart-btn");

  if(cartBtn){

    cartBtn.addEventListener("click", function(){

      const productId = this.dataset.productId;
      const quantity = document.getElementById(`quantity-inp-${productId}`)?.value || 1;
      const url = this.dataset.url;

      const size = window.selectedSize || "";
      const color = window.selectedColor || "";

      fetch(url,{
        method:"POST",
        headers:{
          "Content-Type":"application/x-www-form-urlencoded",
          "X-CSRFToken": csrfToken
        },
        body:new URLSearchParams({
          product_id:productId,
          size:size,
          color:color,
          quantity:quantity
        })
      })
      .then(res=>res.json())
      .then(data=>{

        if(data.status==="success"){
          toastr.success("Məhsul səbətə əlavə olundu");
        }

        else if(data.status==="unauthenticated"){
          toastr.error("Zəhmət olmasa daxil olun");
        }

        else{
          toastr.error(data.message);
        }

      });

    });

  }



  /* ===============================
     MINI CART OPEN
  =============================== */

  const cartButton = document.querySelector(".sideMenuCart");

  if(cartButton){

    const fetchUrl = cartButton.dataset.url;
    const cartViewUrl = cartButton.dataset.carturl;
    const checkoutUrl = cartButton.dataset.checkouturl;

    cartButton.addEventListener("click", async () => {

      const container = document.getElementById("cart-content");

      container.innerHTML = "Yüklənir...";

      try{

        const response = await fetch(fetchUrl);

        if(response.status === 401){
          window.location.href="/auth/login/";
          return;
        }

        const data = await response.json();

        container.innerHTML="";

        const ul=document.createElement("ul");
        ul.className="woocommerce-mini-cart cart_list product_list_widget";

        data.products.forEach(product=>{

          const li=document.createElement("li");
          li.className="woocommerce-mini-cart-item mini_cart_item";

          li.innerHTML=`
          <a href="#"
             class="remove delete-cart-item"
             data-id="${product.cart_id}">
             <i class="fas fa-times"></i>
          </a>

          <a href="/shop/product/${product.slug}/">
            <img src="${product.image}"
                 style="transform:rotate(${product.rotate_degree||0}deg)"
                 width="60">
            ${product.title}
          </a>

          <span class="quantity">
            ${product.quantity} ×
            <span class="woocommerce-Price-amount amount">
              ${product.price} AZN
            </span>
          </span>
          `;

          ul.appendChild(li);

        });

        container.appendChild(ul);

        container.innerHTML += `
        <p class="woocommerce-mini-cart__total total">
          <strong>Ümumi:</strong>
          <span>${data.total} AZN</span>
        </p>

        <p class="woocommerce-mini-cart__buttons buttons">
          <a href="${cartViewUrl}" class="ot-btn">Səbətə Bax</a>
          <a href="${checkoutUrl}" class="ot-btn checkout">Sifariş Et</a>
        </p>
        `;

      }catch(err){

        console.error(err);
        container.innerHTML="Səbət yüklənmədi";

      }

    });

  }



  /* ===============================
     DELETE CART ITEM
  =============================== */

  document.addEventListener("click", function(e){

    const btn = e.target.closest(".delete-cart-item");

    if(!btn) return;

    e.preventDefault();

    const itemId = btn.dataset.id;

    fetch("/user/remove-from-cart/",{
      method:"POST",
      headers:{
        "Content-Type":"application/x-www-form-urlencoded",
        "X-CSRFToken": csrfToken
      },
      body:new URLSearchParams({
        item_id:itemId
      })
    })
    .then(res=>res.json())
    .then(data=>{

      if(data.status==="success"){

        const li = btn.closest("li");

        if(li) li.remove();

        toastr.success("Məhsul səbətdən silindi");

      }

    });

  });



});