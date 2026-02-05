import { Routes } from '@angular/router';
import { authGuard } from '@core/guards/auth.guard';

export const userRegistrationRoutes: Routes = [
  {
    path: '',
    loadComponent: () => import('./pages/user-registration-page.component').then(m => m.UserRegistrationPageComponent),
    canActivate: [authGuard],
  },
];
