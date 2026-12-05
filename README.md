# Pyside6-QML-MVVM

Template repo based in the [MVVM software development achitecture](https://learn.microsoft.com/en-us/dotnet/architecture/maui/mvvm) to provide a modular, yet linear approach to development of hardware-dedpendant software applications.

As such, it is divided in three main layers:

1. **The Frontend (View):** Focuses in the User Interface and User Experience.
   Designs how data is presented and what data the end-user will be able to see and iteract with.
   Packages used: QML and Pyside6.
2. **The Director (View-Model):** Bridges communication between Frontend and Backend.
   Translates the user input from the frontend into an instruction that the backend undestands, also provides a structure of how the data will be used.
3. **The Backend (Model):** Implements a diverse set of drivers to support multiple hardware tools that a DUT may use.
   These tools are ordered by families of functional classes (i.e. Power Supplies, DAQs, etc.) and each family contains the driver of a tool that can provide that functionality.

![1796506728590](image/README/1796506728590.png)

## Release Notes

### 0.1.0

1. Initial commit
