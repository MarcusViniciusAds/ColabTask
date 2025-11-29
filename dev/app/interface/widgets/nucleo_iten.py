from kivy.lang.builder import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import NumericProperty
from kivy.graphics import Color, Line
from kivy.metrics import dp
from dev.app.interface.widgets.iten_behavior import ItenBehavior
from dev.app.domain.useCases.create_nucleo import useCase_createNucleo


Builder.load_file("dev/app/interface/kvLang/Nucleo.kv")

class Nucleo(ItenBehavior, BoxLayout):
    nucleo_container_x = NumericProperty(0)
    nucleo_container_width = NumericProperty(0)

    def __init__(self, titulo='tarefa', descrição='desc', **Kwargs):
        super().__init__(**Kwargs)


        with self.canvas.before:
            Color(0.5, 0.5, 0.5, 1)
            self.line = Line(width=1.2)


        self.bind(pos=self.update_line, size=self.update_line)


        if not titulo.strip():
            titulo = "nome núcleo"
        if not descrição.strip():
            descrição = "descrição"


        self.ids.nucleoTitle.text = titulo
        self.ids.taskDescription.text = descrição


        self.use_case = useCase_createNucleo()
        result = self.use_case.executeCreation(titulo, descrição)
        if result["sucess"]:
            print(result["message"])
        else:
            print("Núcleo não foi criado!")

    def update_line(self, *args):

        self.line.rectangle = (self.x, self.y, self.width, self.height)
