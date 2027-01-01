Mosel Currently Contains:
---
Loader of Jsons into ComfyUI
Converter that takes data and converts to text for preview
Converter that takes data and coverts to image for preview
Editor that takes data and puts it to a UI for editable nodes for modification

Author Notes
---

The architecture docs are out of date, i have chosen to leave them as current notes because some info in them is still relevant to mosel. this doc however takes top priority for development focus

The first milestone is to build a working retrieval based system
it will work as follows;
A custom ComfyUI node will load the llm, it will have two inputs, a prompt (contains the descriptive language prompt), a load of the mosel pose library,
this will allow the loaded llm to read each files metadata and decide 
it will have one output, text commands that will be connected to mosel python interface

mosel python interface will run the given commands by the llm. the command given is a pull request from the library to give the desired pose that the llm has decided is best. this pose will then go into an adaptor for open pose
