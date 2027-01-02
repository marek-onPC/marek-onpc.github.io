import { http, HttpResponse } from 'msw';
import { DUMMY_TOKEN } from '../setupTests';
import type { PasswordAuthCredentials } from '../types';

const authorizedCallHandler = (dummyToken: string) => {
  return http.get('*/api/authtest', ({ request }) => {
    if (request.headers.get('authorization')?.includes(`Bearer ${dummyToken}`)) {
      return HttpResponse.json(
        {
          token: dummyToken
        },
        {
          status: 200
        }
      );
    }

    return HttpResponse.json(
      {
        statusText: 'Invalid token'
      },
      {
        status: 401
      }
    );
  });
};

const _loginHandler = http.post('*/api/login', async ({ request }) => {
  const { username, password } = (await request.json()) as PasswordAuthCredentials;

  if (username === 'username' && password === 'password') {
    return HttpResponse.json(
      {
        token: DUMMY_TOKEN
      },
      {
        status: 200
      }
    );
  }

  return HttpResponse.json(
    {
      statusText: 'Invalid credentials'
    },
    {
      status: 400
    }
  );
});

export const handlers = [_loginHandler];

export { authorizedCallHandler };
