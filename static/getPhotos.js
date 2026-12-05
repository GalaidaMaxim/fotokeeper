console.log("get photo");
const getPhotos = async () => {
  const result = await fetch("/photodata");
  const data = await result.json();
  console.log(data);
};

getPhotos();
