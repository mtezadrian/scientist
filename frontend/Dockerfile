FROM node:18-alpine as build
WORKDIR /app
# copy package files first for caching; package-lock.json optional
COPY package*.json ./
COPY index.html ./
COPY src ./src
COPY vite.config.js ./
COPY tailwind.config.js ./
COPY postcss.config.js ./
# use npm install because package-lock.json may be absent in scaffold
RUN npm install && npm run build

FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
