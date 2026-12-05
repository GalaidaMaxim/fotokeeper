const form = document.querySelector(".addPhoto");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const name = form.name.value;
  const photo = form.photo.files[0];
  if (!name || !photo) {
    console.log("No info");
    return;
  }
  const formData = new FormData(form);
  const result = await fetch("/addphoto", { body: formData, method: "POST" });
  if (result.status == 200) {
    form.reset();
  }
});
