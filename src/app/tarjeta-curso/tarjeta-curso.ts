import { Component, Input, Output, EventEmitter } from '@angular/core';

@Component({
  selector: 'app-tarjeta-curso',
  standalone: true,
  imports: [],
  templateUrl: './tarjeta-curso.html',
  styleUrl: './tarjeta-curso.css'
})
export class TarjetaCurso {

  @Input() curso!: {
    id: number;
    nombre: string;
    docente: string;
    cupos: number;
    icono: string;
  };

  @Output() inscripcion = new EventEmitter<any>();
  @Output() eliminar = new EventEmitter<number>();

  inscrito = false;

  inscribirse() {
    if (this.curso.cupos > 0 && !this.inscrito) {
      this.inscrito = true;
      this.inscripcion.emit(this.curso);
    }
  }

  eliminarCurso() {
    this.eliminar.emit(this.curso.id);
  }

}