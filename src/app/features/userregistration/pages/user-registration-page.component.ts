import { Component, inject, signal, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterModule } from '@angular/router';
import { UserRegistrationService } from '../userregistration.service';
import { RegistrationFormComponent } from '../components/registration-form.component';

@Component({
  selector: 'app-user-registration-page',
  standalone: true,
  imports: [CommonModule, RouterModule, RegistrationFormComponent],
  template: `
    <div class="container mx-auto px-4 py-8">
      <h1 class="text-2xl font-bold mb-4">User Registration</h1>
      <app-registration-form (formSubmit)="handleFormSubmit($event)"></app-registration-form>
    </div>
  `,
  styles: [`
    :host { display: block; }
  `]
})
export class UserRegistrationPageComponent implements OnInit {
  private service = inject(UserRegistrationService);
  
  async ngOnInit() {
    // Initialization logic if needed
  }

  async handleFormSubmit(formData: any) {
    try {
      await this.service.create(formData);
      alert('User registered successfully!');
    } catch (error) {
      console.error('Registration failed', error);
      alert('Registration failed. Please try again.');
    }
  }
}
