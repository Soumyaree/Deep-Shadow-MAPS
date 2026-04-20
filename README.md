
## Make a python venv

```shell
# 1. Create a virtual environment named 'dsm_env'
python3 -m venv dsm_env

# 2. Activate it
# On Windows:
dsm_env\Scripts\activate
# On macOS/Linux:
source dsm_env/bin/activate

# 3. Install your specific requirements
pip install PyOpenGL PyOpenGL_accelerate numpy glfw

# 4. Run your script
python3 deep_shadow.py

# 5. Get out of the environment
deactivate

# 6. Delete the environment folder
# On Windows:
rmdir /s /q dsm_env
# On macOS/Linux:
rm -rf dsm_env
```


## Deep Shadow Maps

Authors: Tom Lokovic and Eric Veach (Pixar Animation Studios)

Abstract: We introduce deep shadow maps, a technique that produces fast, high-quality shadows for primitives such as hair, fur, and smoke. Unlike traditional shadow maps, which store a single depth at each pixel, deep shadow maps store a representation of the fractional visibility through a pixel at all possible depths. Deep shadow maps are prefiltered for faster lookups, support shadows from partially transparent surfaces, and handle motion blur at no extra cost. The algorithm is simple to implement and provides a significant leap in realism for self-shadowing geometry.